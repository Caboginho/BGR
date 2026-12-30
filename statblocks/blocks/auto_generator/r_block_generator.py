"""
Autor: George Silva Alves
Data: 14/03/2026
Descricao: Gerador automatico de blocos a partir de funcoes de pacotes R.

"""

from __future__ import annotations

# Importa json para persistir cache de funcoes.
import json
# Importa re para normalizar nomes de classes.
import re
# Importa subprocess para executar Rscript.
import subprocess
import os
import sys
# Importa datetime para registrar a data de geracao.
from datetime import datetime
# Importa Path para lidar com caminhos.
from pathlib import Path
# Importa importlib para carregar o modulo gerado dinamicamente.
import importlib.util

# Importa o bloco base que servira de heranca.
from NodeGraphQt.base.model import NodeModel
from statblocks.core.base_block import BaseBlock
from statblocks.execution.r_runner import obter_executavel_rscript, construir_ambiente_r


RESERVED_NODE_PROPERTIES = set(NodeModel().properties.keys())


def _subprocess_sem_console_kwargs() -> dict[str, object]:
    """Retorna argumentos para evitar janela de console no Windows."""
    if os.name != "nt":
        return {}
    kwargs: dict[str, object] = {}
    creationflags = int(getattr(subprocess, "CREATE_NO_WINDOW", 0))
    if creationflags:
        kwargs["creationflags"] = creationflags
    startupinfo_cls = getattr(subprocess, "STARTUPINFO", None)
    if startupinfo_cls is not None:
        startupinfo = startupinfo_cls()
        startupinfo.dwFlags |= int(getattr(subprocess, "STARTF_USESHOWWINDOW", 0))
        startupinfo.wShowWindow = 0
        kwargs["startupinfo"] = startupinfo
    return kwargs


def _resolver_base_dir_auto_generator() -> Path:
    """Resolve a pasta base do auto-gerador, inclusive no executável."""
    if getattr(sys, "frozen", False):
        return Path(sys.executable).resolve().parent / "dados_usuario" / "auto_generator"
    return Path(__file__).resolve().parent


def obter_diretorio_cache_auto_generator() -> Path:
    """Retorna a pasta efetiva de cache do auto-gerador."""
    return _resolver_base_dir_auto_generator() / "cache"


def obter_diretorio_generated_auto_generator() -> Path:
    """Retorna a pasta efetiva dos módulos auto-gerados."""
    return _resolver_base_dir_auto_generator() / "generated"


def normalizar_nome_propriedade_arg(arg_name: str) -> str:
    """Normaliza argumentos que conflitam com propriedades reservadas do NodeGraphQt."""
    nome = (arg_name or "").strip()
    if not nome:
        return nome
    if nome in RESERVED_NODE_PROPERTIES:
        return f"arg_{nome}"
    return nome


class RBlockGenerator:
    """
    Classe responsavel por:
    - consultar o R via subprocess,
    - listar funcoes de um pacote,
    - extrair argumentos com formals(),
    - gerar classes Python que herdam de BaseBlock,
    - salvar cache em JSON para evitar retrabalho.
    """

    def __init__(self, base_dir: Path | None = None) -> None:
        # Define a pasta base do gerador.
        if base_dir is None:
            base_dir = _resolver_base_dir_auto_generator()
        self._base_dir = base_dir

        # Define pastas de cache e de codigo gerado.
        self._cache_dir = self._base_dir / "cache"
        self._generated_dir = self._base_dir / "generated"

        # Garante que as pastas existam.
        self._cache_dir.mkdir(parents=True, exist_ok=True)
        self._generated_dir.mkdir(parents=True, exist_ok=True)

    def gerar_blocos(self, pacote: str, force: bool = False) -> tuple[Path, list[type[BaseBlock]]]:
        """
        Gera (ou reaproveita) blocos para um pacote R.

        Retorna:
        - caminho do modulo gerado
        - lista de classes carregadas para registrar no NodeGraphQt
        """
        # Normaliza o nome do pacote.
        pacote = pacote.strip()
        if not pacote:
            raise RuntimeError("Nome do pacote R vazio.")

        # Valida caracteres basicos para reduzir risco de comando malformado.
        if not re.match(r"^[A-Za-z0-9._]+$", pacote):
            raise RuntimeError("Nome do pacote contem caracteres invalidos.")

        # Tenta carregar do cache, se permitido.
        dados_cache = None if force else self._ler_cache(pacote)
        versao_atual = self._obter_versao_pacote_r(pacote)

        # Invalida cache automaticamente quando a versao do pacote muda.
        if dados_cache is not None:
            versao_cache = str(dados_cache.get("package_version", "") or "")
            if versao_cache != versao_atual:
                dados_cache = None

        # Se nao existir cache, coleta do R.
        if dados_cache is None:
            funcoes = self._coletar_funcoes_do_r(pacote)
            dados_cache = {
                "package": pacote,
                "package_version": versao_atual,
                "generated_at": datetime.now().isoformat(),
                "functions": funcoes,
            }
            self._salvar_cache(pacote, dados_cache)

        # Gera o modulo Python com as classes.
        modulo_path = self._gerar_modulo_python(pacote, dados_cache["functions"])

        # Importa o modulo e devolve as classes.
        classes = self._carregar_classes(modulo_path)
        return modulo_path, classes

    def listar_pacotes_instalados(self) -> list[str]:
        """Lista pacotes R instalados no ambiente atual."""
        return sorted(self.listar_pacotes_instalados_com_versao().keys())

    def carregar_blocos_do_cache(self, pacote: str) -> tuple[Path, list[type[BaseBlock]]]:
        """Carrega modulo e metadados ja gerados sem consultar o R."""
        pacote = (pacote or "").strip()
        if not pacote:
            raise RuntimeError("Nome do pacote R vazio.")
        cache_path = self._cache_dir / f"{pacote}.json"
        modulo_path = self._generated_dir / f"{pacote}_blocks.py"
        if not cache_path.exists() or not modulo_path.exists():
            raise RuntimeError(f"Cache de blocos nao encontrado para o pacote: {pacote}")
        return modulo_path, self._carregar_classes(modulo_path)

    def listar_pacotes_instalados_com_versao(self) -> dict[str, str]:
        """Lista pacotes R instalados com suas versoes."""
        script_r = (
            "ip <- as.data.frame(installed.packages(), stringsAsFactors=FALSE)\n"
            "for (i in seq_len(nrow(ip))) {\n"
            "  cat(ip$Package[i], ip$Version[i], sep='|')\n"
            "  cat('\\n')\n"
            "}\n"
        )
        result = self._executar_rscript(script_r, "_tmp_list_packages_versions.R")
        pacotes: dict[str, str] = {}
        for linha in result.stdout.splitlines():
            linha = linha.strip()
            if not linha or "|" not in linha:
                continue
            pkg, ver = linha.split("|", 1)
            pkg = pkg.strip()
            ver = ver.strip()
            if pkg:
                pacotes[pkg] = ver
        return pacotes

    def _obter_versao_pacote_r(self, pacote: str) -> str:
        """Consulta a versao instalada de um pacote R."""
        script_r = (
            f'pkg <- "{pacote}"\n'
            "ok <- suppressWarnings(requireNamespace(pkg, quietly=TRUE))\n"
            "if (!ok) {\n"
            "  cat('PACOTE_NAO_INSTALADO')\n"
            "  quit(status=2)\n"
            "}\n"
            "cat(as.character(utils::packageVersion(pkg)))\n"
        )
        result = self._executar_rscript(script_r, f"_tmp_{pacote}_version.R", allow_code_2=True)
        if result.returncode == 2 or "PACOTE_NAO_INSTALADO" in result.stdout:
            raise RuntimeError(f"Pacote R nao instalado: {pacote}")
        versao = result.stdout.strip()
        if not versao:
            raise RuntimeError(f"Nao foi possivel obter versao do pacote: {pacote}")
        return versao

    def _executar_rscript(self, script_r: str, temp_name: str, allow_code_2: bool = False):
        """Executa um script temporario no Rscript e retorna CompletedProcess."""
        script_path = self._cache_dir / temp_name
        script_path.write_text(script_r, encoding="utf-8")
        result = subprocess.run(
            [obter_executavel_rscript("rscript"), str(script_path)],
            capture_output=True,
            text=True,
            env=construir_ambiente_r(),
            **_subprocess_sem_console_kwargs(),
        )
        try:
            script_path.unlink(missing_ok=True)
        except OSError:
            pass
        if result.returncode != 0 and not (allow_code_2 and result.returncode == 2):
            stderr = result.stderr.strip()
            stdout = result.stdout.strip()
            mensagem = stderr or stdout or "Falha ao executar Rscript."
            raise RuntimeError(mensagem)
        return result

    def _ler_cache(self, pacote: str) -> dict | None:
        """Le o cache JSON se existir."""
        cache_path = self._cache_dir / f"{pacote}.json"
        if not cache_path.exists():
            return None
        try:
            return json.loads(cache_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            # Se o cache estiver corrompido, ignora.
            return None

    def _salvar_cache(self, pacote: str, dados: dict) -> None:
        """Salva o cache JSON para reutilizacao futura."""
        cache_path = self._cache_dir / f"{pacote}.json"
        cache_path.write_text(json.dumps(dados, indent=2, ensure_ascii=False), encoding="utf-8")

    def _coletar_funcoes_do_r(self, pacote: str) -> list[dict]:
        """
        Chama o R para listar funcoes e argumentos do pacote.

        A estrategia eh:
        - Carregar o pacote com library().
        - Listar objetos via ls("package:pacote").
        - Filtrar apenas objetos que sao funcoes.
        - Obter argumentos via formals().
        """
        script_r = self._montar_script_r(pacote)

        # Observacao tecnica:
        # Em alguns ambientes Windows, o uso de "-e" pode causar falha nativa.
        # Para garantir estabilidade, escrevemos o script em arquivo e chamamos
        # "Rscript caminho_do_arquivo".
        script_path = self._cache_dir / f"_tmp_{pacote}_list_funcs.R"
        script_path.write_text(script_r, encoding="utf-8")

        # Executa o Rscript e captura stdout/stderr.
        result = subprocess.run(
            [obter_executavel_rscript("rscript"), str(script_path)],
            capture_output=True,
            text=True,
            env=construir_ambiente_r(),
            **_subprocess_sem_console_kwargs(),
        )

        # Remove o arquivo temporario ao final.
        try:
            script_path.unlink(missing_ok=True)
        except OSError:
            # Se nao conseguir remover, apenas ignora.
            pass

        # Se falhar, mostra mensagem detalhada.
        if result.returncode != 0:
            stderr = result.stderr.strip()
            stdout = result.stdout.strip()
            mensagem = stderr or stdout or "Falha ao executar Rscript."
            raise RuntimeError(mensagem)

        # Faz o parse das linhas do R.
        funcoes: list[dict] = []
        nome_valido = re.compile(r"^[A-Za-z][A-Za-z0-9._]*$")
        for line in result.stdout.splitlines():
            line = line.strip()
            if not line:
                continue
            if "|" not in line:
                continue
            parts = line.split("|", 3)
            nome = parts[0]
            if not nome_valido.match(nome):
                # Ignora operadores e simbolos especiais para evitar blocos quebrados.
                continue
            args_txt = parts[1] if len(parts) > 1 else ""
            titulo = parts[2] if len(parts) > 2 else ""
            help_txt = parts[3] if len(parts) > 3 else ""
            args = [a for a in args_txt.split(",") if a] if args_txt else []
            categoria = self._categorizar_funcao(nome, titulo)
            funcoes.append(
                {
                    "name": nome,
                    "args": args,
                    "title": titulo,
                    "help": help_txt,
                    "category": categoria,
                }
            )

        # Valida se encontrou algo.
        if not funcoes:
            raise RuntimeError(f"Nenhuma funcao encontrada no pacote '{pacote}'.")

        return funcoes

    def _categorizar_funcao(self, nome: str, titulo: str | None = None) -> str:
        """Classifica funcoes por heuristicas simples."""
        nome = (nome or "").lower()
        titulo = (titulo or "").lower()
        texto = f"{nome} {titulo}"
        if any(k in texto for k in ["plot", "hist", "box", "bar", "gg", "heat", "density"]):
            return "Graficos"
        if any(k in texto for k in ["anova", "t.test", "test", "lm", "glm", "cor", "pca", "regress", "dist"]):
            return "Estatistica"
        if any(k in texto for k in ["read", "load", "import", "open"]):
            return "Entradas"
        if any(k in texto for k in ["write", "export", "save", "pdf"]):
            return "Exportacao"
        if any(k in texto for k in ["join", "merge", "filter", "select", "mutate", "arrange", "pivot", "group"]):
            return "Transformacoes"
        return "Outros"

    def _montar_script_r(self, pacote: str) -> str:
        """
        Gera um script R minimalista e robusto:
        - Carrega o pacote.
        - Varre funcoes.
        - Imprime uma linha por funcao no formato:
          nome|arg1,arg2,arg3
        """
        return f"""
pkg <- "{pacote}"
suppressPackageStartupMessages(library(pkg, character.only=TRUE))
env <- as.environment(paste0("package:", pkg))
objs <- ls(env)
get_help_lines <- function(fname, n=4) {{
  h <- tryCatch(help(fname, package=pkg), error=function(e) NULL)
  if (is.null(h)) return(character(0))
  rd <- tryCatch(utils:::.getHelpFile(h), error=function(e) NULL)
  if (is.null(rd)) return(character(0))
  txt <- tryCatch(tools::Rd2txt(rd), error=function(e) NULL)
  if (is.null(txt)) return(character(0))
  lines <- trimws(as.character(txt))
  lines <- lines[lines != ""]
  if (length(lines) == 0) return(character(0))
  # Remove separadores e evita o pipe no texto.
  lines <- gsub("\\\\|", "/", lines)
  return(lines[1:min(n, length(lines))])
}}
for (obj in objs) {{
  val <- get(obj, envir=env)
  if (is.function(val)) {{
    fml <- tryCatch(formals(val), error=function(e) NULL)
    if (is.null(fml)) {{
      args <- character(0)
    }} else {{
      args <- names(fml)
      if (is.null(args)) args <- character(0)
    }}
    args <- args[args != "..."]
    help_lines <- get_help_lines(obj, n=4)
    titulo <- if (length(help_lines) > 0) help_lines[1] else ""
    resumo <- if (length(help_lines) > 1) paste(help_lines[-1], collapse=" / ") else ""
    cat(obj, paste(args, collapse=","), titulo, resumo, sep="|")
    cat("\\n")
  }}
}}
"""

    def _gerar_modulo_python(self, pacote: str, funcoes: list[dict]) -> Path:
        """
        Gera o modulo Python com classes BaseBlock.

        Observacao: o arquivo gerado eh totalmente deterministico com base
        no cache, o que facilita reprodutibilidade e diffs de versao.
        """
        # Define o caminho do modulo.
        module_path = self._generated_dir / f"{pacote}_blocks.py"

        # Monta o conteudo do arquivo.
        linhas: list[str] = []
        linhas.append('"""')
        linhas.append("Autor: George Silva Alves")
        linhas.append(f"Data: {datetime.now().strftime('%d/%m/%Y')}")
        linhas.append(
            "Descricao: Blocos auto-gerados a partir de funcoes do pacote R "
            f"'{pacote}'."
        )
        linhas.append("")
        linhas.append(
            "Este arquivo eh gerado automaticamente. Se voce precisar alterar "
            "o comportamento, edite o gerador em "
            "'blocks/auto_generator/r_block_generator.py'."
        )
        linhas.append('"""')
        linhas.append("")
        linhas.append("from __future__ import annotations")
        linhas.append("")
        linhas.append("# Importa o BaseBlock do StatBlocks.")
        linhas.append("from statblocks.core.base_block import BaseBlock")
        linhas.append("")

        # Defaults para argumentos comuns de graficos e funcoes R.
        defaults_args = {
            "col": "\"blue\"",
            "lwd": "1",
            "lty": "1",
            "pch": "16",
            "main": "\"\"",
            "xlab": "\"\"",
            "ylab": "\"\"",
            "cex": "1",
        }

        # Gera cada classe.
        for func in funcoes:
            func_name = func["name"]
            args = func.get("args", [])
            class_name = self._class_name(pacote, func_name)
            arg_property_map = {
                arg: normalizar_nome_propriedade_arg(arg)
                for arg in args
                if normalizar_nome_propriedade_arg(arg) != arg
            }

            # Docstring extensa para cada classe.
            linhas.append("")
            linhas.append(f"class {class_name}(BaseBlock):")
            linhas.append('    """')
            linhas.append(f"    Bloco auto-gerado para a funcao R '{func_name}'.")
            titulo = func.get("title", "")
            if titulo:
                linhas.append("")
                linhas.append(f"    Dica do R Help: {titulo}")
            resumo = func.get("help", "")
            if resumo:
                linhas.append("")
                linhas.append(f"    Contexto adicional: {resumo}")
            linhas.append("")
            linhas.append("    Esta classe segue um padrao simples:")
            linhas.append("    - Uma entrada opcional 'data'.")
            linhas.append("    - Uma saida inferida por categoria (data/result/plot).")
            linhas.append("    - Campos de texto para cada argumento da funcao.")
            linhas.append("")
            linhas.append("    Observacao cientifica:")
            linhas.append("    Cada argumento eh tratado como string e inserido")
            linhas.append("    diretamente no script R. Isso permite flexibilidade,")
            linhas.append("    mas exige cuidado do usuario ao digitar expressao R.")
            linhas.append('    """')
            linhas.append("")
            linhas.append(f'    NODE_NAME = "{func_name}"')
            if arg_property_map:
                linhas.append(f"    ARG_PROPERTY_MAP = {arg_property_map!r}")
            linhas.append("")
            linhas.append("    def __init__(self) -> None:")
            linhas.append("        # Inicializa o bloco base.")
            linhas.append("        super().__init__()")
            linhas.append("        # Entrada principal (opcional).")
            linhas.append('        self.add_input("data")')
            linhas.append("        # Define porta de saida conforme categoria da funcao.")
            categoria = (func.get("category") or "").strip().lower()
            if categoria in {"entradas", "transformacoes"}:
                output_port = "data"
            elif categoria == "graficos":
                output_port = "plot"
                linhas.append("        self.IS_PLOT_NODE = True")
            else:
                output_port = "result"
            linhas.append(f'        self.add_output("{output_port}")')

            # Adiciona entradas de parametros.
            for arg in args:
                prop_name = arg_property_map.get(arg, arg)
                # Aplica valor padrao quando definido.
                default = defaults_args.get(arg, "")
                if default:
                    # Usa repr para manter aspas corretas no arquivo gerado.
                    linhas.append(
                        f'        self.add_text_input("{prop_name}", "{arg}", text={default!r}, tab="Parameters")'
                    )
                else:
                    linhas.append(
                        f'        self.add_text_input("{prop_name}", "{arg}", tab="Parameters")'
                    )

            linhas.append("")
            linhas.append("    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:")
            linhas.append("        # Recupera a variavel de entrada, se existir.")
            linhas.append('        data_var = inputs.get("data")')
            linhas.append("        # Lista de argumentos que serao passados para a funcao R.")
            linhas.append("        args_parts = []")
            linhas.append("        # Flag para saber se usamos data_var em algum argumento.")
            linhas.append("        data_usado = False")
            linhas.append("")
            linhas.append("        # Mapeia argumentos de forma deterministica.")
            linhas.append("        for arg in " + repr(args) + ":")
            linhas.append("            # Caso especial: argumento 'data'.")
            linhas.append("            if arg == 'data' and data_var:")
            linhas.append("                args_parts.append(f\"{arg}={data_var}\")")
            linhas.append("                data_usado = True")
            linhas.append("                continue")
            linhas.append("")
            linhas.append("            # Caso especial: argumento 'x' se 'data' nao existir.")
            linhas.append("            if arg == 'x' and data_var and not data_usado:")
            linhas.append("                args_parts.append(f\"{arg}={data_var}\")")
            linhas.append("                data_usado = True")
            linhas.append("                continue")
            linhas.append("")
            linhas.append("            # Usa o valor digitado pelo usuario.")
            linhas.append("            valor = self.get_texto(arg)")
            linhas.append("            if valor:")
            linhas.append("                args_parts.append(f\"{arg}={valor}\")")
            linhas.append("")
            linhas.append("        # Se a entrada existe e nao foi usada, injeta como posicional.")
            linhas.append("        if data_var and not data_usado:")
            linhas.append("            args_parts.insert(0, data_var)")
            linhas.append("")
            linhas.append("        # Monta a chamada R.")
            linhas.append(f'        chamada = "{func_name}(" + ", ".join(args_parts) + ")"')
            linhas.append("        # Define a variavel de saida.")
            linhas.append(f'        out_var = outputs.get("{output_port}", "{output_port}")')
            linhas.append("        # Em funcoes de plot, a chamada deve ocorrer sem atribuicao.")
            if output_port == "plot":
                linhas.append("        return chamada")
            else:
                linhas.append("        # Retorna a linha R final.")
                linhas.append("        return f\"{out_var} <- {chamada}\"")

        # Escreve no arquivo.
        module_path.write_text("\n".join(linhas), encoding="utf-8")
        return module_path

    def _class_name(self, pacote: str, func_name: str) -> str:
        """
        Converte nome de funcao em nome de classe valido.

        Exemplo:
        - pacote: stats
        - funcao: as.data.frame
        - classe: StatsAsDataFrameBlock
        """
        # Remove caracteres nao alfanumericos e separa em partes.
        partes = re.split(r"[^A-Za-z0-9]+", func_name)
        partes = [p for p in partes if p]
        # Monta camel case da funcao.
        func_camel = "".join(p.capitalize() for p in partes) or "Func"

        # Camel case do pacote.
        pkg_camel = "".join(p.capitalize() for p in re.split(r"[^A-Za-z0-9]+", pacote) if p)

        return f"{pkg_camel}{func_camel}Block"

    def class_name(self, pacote: str, func_name: str) -> str:
        """Retorna o nome da classe para um pacote/funcao."""
        return self._class_name(pacote, func_name)

    def _carregar_classes(self, modulo_path: Path) -> list[type[BaseBlock]]:
        """
        Carrega o modulo gerado e retorna classes BaseBlock encontradas.

        Esse passo eh essencial para registrar dinamicamente no NodeGraphQt.
        """
        # Carrega o modulo via importlib.
        spec = importlib.util.spec_from_file_location(modulo_path.stem, modulo_path)
        if spec is None or spec.loader is None:
            raise RuntimeError("Nao foi possivel carregar o modulo gerado.")

        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)  # type: ignore[call-arg]

        # Varre os atributos e filtra subclasses de BaseBlock.
        classes: list[type[BaseBlock]] = []
        for value in module.__dict__.values():
            if isinstance(value, type) and issubclass(value, BaseBlock):
                # Evita incluir a propria BaseBlock.
                if value is BaseBlock:
                    continue
                classes.append(value)

        return classes
