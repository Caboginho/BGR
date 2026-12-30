"""
Autor: George Silva Alves
Data: 21/03/2026
Descricao: Servico de diretorios e arquivos de usuario do BGR.
"""

from __future__ import annotations

import shutil
import sys

from pathlib import Path

from statblocks.blocks.auto_generator.r_block_generator import (
    obter_diretorio_cache_auto_generator,
    obter_diretorio_generated_auto_generator,
)


def diretorio_base_execucao_global() -> Path:
    """Retorna o diretorio base da execucao atual, inclusive no executavel."""
    if getattr(sys, "frozen", False):
        return Path(sys.executable).resolve().parent
    return Path.cwd()


class UserDataService:
    """Centraliza resolucao de caminhos e estrutura de dados do usuario."""

    def __init__(self, project_root: Path, base_dir: Path | None = None) -> None:
        self._project_root = Path(project_root).resolve()
        self._base_dir = Path(base_dir).resolve() if base_dir else diretorio_base_execucao_global()

    def diretorio_base_execucao(self) -> Path:
        """Retorna o diretorio base da execucao atual."""
        return self._base_dir

    def diretorio_dados_usuario(self) -> Path:
        """Retorna a pasta externa usada para dados e projetos do usuario."""
        return self.diretorio_base_execucao() / "dados_usuario"

    def diretorio_dados_usuario_data(self) -> Path:
        """Retorna a subpasta padrao para bases de dados do usuario."""
        return self.diretorio_dados_usuario() / "data"

    def diretorio_projetos_usuario(self) -> Path:
        """Retorna a subpasta padrao para projetos salvos do usuario."""
        return self.diretorio_dados_usuario() / "projetos"

    def diretorio_exportacoes_usuario(self) -> Path:
        """Retorna a subpasta padrao para arquivos exportados pelo usuario."""
        return self.diretorio_dados_usuario() / "exportacoes"

    def garantir_diretorio_dados_usuario(self) -> Path:
        """Cria a estrutura externa do usuario ao lado do executavel quando necessario."""
        pasta = self.diretorio_dados_usuario()
        try:
            pasta.mkdir(parents=True, exist_ok=True)
            self.diretorio_dados_usuario_data().mkdir(parents=True, exist_ok=True)
            self.diretorio_projetos_usuario().mkdir(parents=True, exist_ok=True)
            self.diretorio_exportacoes_usuario().mkdir(parents=True, exist_ok=True)
            (pasta / "logs").mkdir(parents=True, exist_ok=True)
        except Exception:
            return pasta
        readme = pasta / "LEIA-ME.txt"
        if not readme.exists():
            readme.write_text(
                "BGR - Pasta de trabalho do usuario\n\n"
                "Estrutura criada automaticamente ao lado do executavel:\n"
                "- data/: bases de dados usadas pelos blocos de entrada\n"
                "- projetos/: pipelines salvos pelo usuario\n"
                "- exportacoes/: arquivos exportados manualmente\n"
                "- logs/: diagnosticos da aplicacao\n\n"
                "No bloco de entrada, voce pode informar apenas o nome do arquivo\n"
                "quando ele estiver em dados_usuario/data.\n",
                encoding="utf-8",
            )
        readme_data = self.diretorio_dados_usuario_data() / "LEIA-ME-DADOS.txt"
        if not readme_data.exists():
            readme_data.write_text(
                "Coloque aqui arquivos .csv, .txt, .tsv, .xlsx, .json e .db.\n"
                "Os exemplos distribuidos com o BGR tambem sao copiados para esta pasta.\n",
                encoding="utf-8",
            )
        self.copiar_bases_exemplo_para_dados_usuario(pasta)
        self.copiar_recursos_auto_generator_para_dados_usuario()
        return pasta

    def copiar_bases_exemplo_para_dados_usuario(self, pasta: Path | None = None) -> None:
        """Replica as bases de exemplo para dados_usuario/data sem sobrescrever o usuario."""
        base_destino = pasta if pasta is not None else self.diretorio_dados_usuario()
        destino_data = base_destino / "data"
        candidatos_origem = [
            self.diretorio_base_execucao() / "_internal" / "data",
            self.diretorio_base_execucao() / "data",
            self._project_root / "data",
            Path("data"),
        ]
        origem = next((base for base in candidatos_origem if base.exists() and base.is_dir()), None)
        if origem is None:
            return
        extensoes = {".csv", ".tsv", ".txt", ".xlsx", ".json", ".db"}
        for item in origem.iterdir():
            if not item.is_file() or item.suffix.lower() not in extensoes:
                continue
            destino = destino_data / item.name
            if destino.exists():
                continue
            try:
                shutil.copy2(item, destino)
            except Exception:
                continue

    def copiar_recursos_auto_generator_para_dados_usuario(self) -> None:
        """Replica cache e modulos auto-gerados do bundle para a pasta externa do usuario."""
        if not getattr(sys, "frozen", False):
            return

        origem_base = self._project_root / "statblocks" / "blocks" / "auto_generator"
        if not origem_base.exists():
            return

        pares = [
            (origem_base / "cache", obter_diretorio_cache_auto_generator()),
            (origem_base / "generated", obter_diretorio_generated_auto_generator()),
        ]
        for origem_dir, destino_dir in pares:
            if not origem_dir.exists() or not origem_dir.is_dir():
                continue
            destino_dir.mkdir(parents=True, exist_ok=True)
            for item in origem_dir.iterdir():
                if not item.is_file():
                    continue
                destino = destino_dir / item.name
                if destino.exists():
                    continue
                try:
                    shutil.copy2(item, destino)
                except Exception:
                    continue

    def caminho_exportacao_padrao(self, nome_arquivo: str) -> Path:
        """Monta um caminho padrao em dados_usuario/exportacoes para salvar arquivos."""
        base = self.diretorio_exportacoes_usuario()
        try:
            base.mkdir(parents=True, exist_ok=True)
        except Exception:
            pass
        return base / nome_arquivo

    def limpar_output_transitorio(self, output_dir: Path | None = None) -> None:
        """Apaga artefatos temporarios de execucao ao fechar o programa."""
        base = output_dir or Path("output")
        if not base.exists():
            return
        for item in base.iterdir():
            try:
                if item.is_dir():
                    shutil.rmtree(item, ignore_errors=True)
                else:
                    item.unlink(missing_ok=True)
            except Exception:
                continue
        for nome in ["plots", "stats", "tables"]:
            try:
                (base / nome).mkdir(parents=True, exist_ok=True)
            except Exception:
                continue
