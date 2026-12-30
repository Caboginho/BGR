"""
Autor: George Silva Alves
Data: 14/03/2026
Descricao: Utilitarios para salvar e executar scripts R com suporte a backend
Rscript e rpy2 (fallback automatico).
"""

from __future__ import annotations

# Importa Path para lidar com caminhos de arquivos.
from pathlib import Path
# Importa subprocess para chamar o Rscript.
import subprocess
import argparse
import os
import shutil
import sys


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


def salvar_script_r(script: str, path: Path) -> None:
    """Salva o script R em disco."""
    # Garante que a pasta existe.
    path.parent.mkdir(parents=True, exist_ok=True)
    # Escreve o conteudo em UTF-8.
    path.write_text(script, encoding="utf-8")


def executar_script_r(path: Path) -> None:
    """Executa o script no backend automatico (Rscript ou rpy2)."""
    backend = detectar_backend_r()
    if backend == "rpy2":
        executar_script_r_rpy2(path)
        return
    executar_script_r_rscript(path)


def _dirs_base_r_portatil() -> list[Path]:
    """Monta lista de pastas candidatas para localizar um R portatil."""
    candidatos: list[Path] = []

    env_dir = os.environ.get("STATBLOCKS_PORTABLE_R_DIR", "").strip()
    if env_dir:
        candidatos.append(Path(env_dir))

    if getattr(sys, "frozen", False):
        exe_dir = Path(sys.executable).resolve().parent
        candidatos.append(exe_dir)
        meipass = getattr(sys, "_MEIPASS", "")
        if meipass:
            candidatos.append(Path(meipass))
    else:
        projeto = Path(__file__).resolve().parents[2]
        candidatos.append(projeto)
        candidatos.append(Path.cwd())

    unicos: list[Path] = []
    vistos: set[str] = set()
    for item in candidatos:
        chave = str(item)
        if chave in vistos:
            continue
        vistos.add(chave)
        unicos.append(item)
    return unicos


def localizar_r_portatil_dir() -> Path | None:
    """Localiza a raiz de um R portatil embarcado no pacote do projeto."""
    for base_dir in _dirs_base_r_portatil():
        if not base_dir:
            continue
        candidatos = [
            base_dir / "portable_r",
            base_dir,
        ]
        for candidato in candidatos:
            if not candidato.exists():
                continue
            if (candidato / "bin" / "Rscript.exe").exists():
                return candidato
            if (candidato / "bin" / "x64" / "Rscript.exe").exists():
                return candidato
    return None


def obter_executavel_rscript(preferido: str = "auto") -> str:
    """Resolve o executavel do Rscript, priorizando o R portatil embarcado."""
    pref = (preferido or "auto").strip().lower()
    portatil = localizar_r_portatil_dir()
    if portatil is not None:
        exe_x64 = portatil / "bin" / "x64" / "Rscript.exe"
        exe_bin = portatil / "bin" / "Rscript.exe"
        if exe_x64.exists():
            return str(exe_x64)
        if exe_bin.exists():
            return str(exe_bin)

    caminho_path = shutil.which("Rscript")
    if caminho_path:
        return caminho_path

    if pref == "rscript":
        return "Rscript"
    return "Rscript"


def construir_ambiente_r(base_env: dict[str, str] | None = None) -> dict[str, str]:
    """Constroi variaveis de ambiente para usar R local ou portatil."""
    env = dict(base_env or os.environ)
    portatil = localizar_r_portatil_dir()
    if portatil is None:
        return env

    bin_dir = portatil / "bin"
    bin_x64_dir = bin_dir / "x64"
    path_parts = []
    if bin_x64_dir.exists():
        path_parts.append(str(bin_x64_dir))
    if bin_dir.exists():
        path_parts.append(str(bin_dir))
    if env.get("PATH"):
        path_parts.append(env["PATH"])
    env["PATH"] = os.pathsep.join(path_parts)
    env["R_HOME"] = str(portatil)
    lib_user_dir = portatil / "library_user"
    lib_site_dir = portatil / "site-library"
    lib_paths = []
    if lib_user_dir.exists():
        lib_paths.append(str(lib_user_dir))
    if lib_site_dir.exists():
        lib_paths.append(str(lib_site_dir))
    if lib_paths:
        env["R_LIBS_USER"] = str(lib_user_dir if lib_user_dir.exists() else lib_paths[0])
        env["R_LIBS_SITE"] = os.pathsep.join(lib_paths)
    return env


def detectar_backend_r(preferido: str = "auto") -> str:
    """Resolve backend de execucao do R."""
    pref = (preferido or "auto").strip().lower()
    if pref == "rscript":
        return "rscript"
    if pref == "rpy2":
        return "rpy2" if rpy2_disponivel() else "rscript"
    # auto: prioriza Rscript para manter compatibilidade com processos externos.
    if localizar_r_portatil_dir() is not None or shutil.which("Rscript"):
        return "rscript"
    if rpy2_disponivel():
        return "rpy2"
    return "rscript"


def rpy2_disponivel() -> bool:
    """Indica se rpy2 esta disponivel no ambiente Python."""
    try:
        import rpy2.robjects  # type: ignore  # noqa: F401
        return True
    except Exception:
        return False


def executar_script_r_rscript(path: Path) -> None:
    """Executa o script via Rscript e propaga erros."""
    # Valida a existencia do arquivo.
    if not path.exists():
        raise RuntimeError(f"Script R nao encontrado: {path}")

    # Executa o Rscript e captura a saida para diagnostico.
    result = subprocess.run(
        [obter_executavel_rscript("rscript"), str(path)],
        capture_output=True,
        text=True,
        env=construir_ambiente_r(),
        **_subprocess_sem_console_kwargs(),
    )
    if result.returncode != 0:
        stderr = result.stderr.strip() or "Rscript falhou sem mensagem de erro."
        raise RuntimeError(stderr)


def executar_script_r_rpy2(path: Path, emit_output: bool = False) -> str:
    """Executa o script com rpy2 dentro do processo Python."""
    if not path.exists():
        raise RuntimeError(f"Script R nao encontrado: {path}")
    try:
        from rpy2 import robjects  # type: ignore
        from rpy2.rinterface_lib import callbacks  # type: ignore
    except Exception as exc:
        raise RuntimeError(f"rpy2 nao disponivel: {exc}") from exc

    output: list[str] = []
    old_print = callbacks.consolewrite_print
    old_warn = callbacks.consolewrite_warnerror
    callbacks.consolewrite_print = lambda x: output.append(str(x))
    callbacks.consolewrite_warnerror = lambda x: output.append(str(x))

    try:
        script = (
            "tryCatch({"
            f"source('{path.as_posix()}', echo=TRUE, print.eval=TRUE, chdir=TRUE)"
            "}, error=function(e){"
            "cat(conditionMessage(e)); quit(status=2)"
            "})"
        )
        robjects.r(script)
    except Exception as exc:
        detalhe = "".join(output).strip()
        if detalhe:
            raise RuntimeError(detalhe) from exc
        raise RuntimeError(str(exc)) from exc
    finally:
        callbacks.consolewrite_print = old_print
        callbacks.consolewrite_warnerror = old_warn
    saida = "".join(output)
    if emit_output and saida:
        print(saida, end="")
    return saida


def executar_pipeline(script: str, output_dir: Path | None = None) -> Path:
    """Salva o script como pipeline.R, executa e retorna o PNG gerado."""
    # Usa a pasta output por padrao.
    if output_dir is None:
        output_dir = Path("output")

    # Define caminhos padrao de saida.
    script_path = output_dir / "pipeline.R"
    imagem_path = output_dir / "output.png"

    # Salva o script e executa.
    salvar_script_r(script, script_path)
    executar_script_r(script_path)

    # Valida se o PNG foi gerado.
    if not imagem_path.exists():
        raise RuntimeError("Imagem nao gerada: output/output.png")

    # Retorna o caminho para a imagem.
    return imagem_path


def _cli_main() -> int:
    """CLI simples para executar script R via backend escolhido."""
    parser = argparse.ArgumentParser(description="Executor R do BGR.")
    parser.add_argument("--script", required=True, help="Caminho do script .R")
    parser.add_argument(
        "--backend",
        default="auto",
        choices=["auto", "rscript", "rpy2"],
        help="Backend de execucao do R.",
    )
    args = parser.parse_args()

    path = Path(args.script)
    backend = detectar_backend_r(args.backend)
    try:
        if backend == "rpy2":
            executar_script_r_rpy2(path, emit_output=True)
        else:
            executar_script_r_rscript(path)
        return 0
    except Exception as exc:
        print(str(exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(_cli_main())
