"""
Autor: George Silva Alves
Data: 21/03/2026
Descricao: Workers de background e utilitarios de cache usados pela interface.
"""

from __future__ import annotations

import json
import subprocess

from pathlib import Path

from PySide6.QtCore import QObject, Signal

from statblocks.blocks.auto_generator.r_block_generator import (
    RBlockGenerator,
    obter_diretorio_cache_auto_generator,
    obter_diretorio_generated_auto_generator,
)
from statblocks.execution.r_runner import (
    _subprocess_sem_console_kwargs,
    construir_ambiente_r,
    obter_executavel_rscript,
)


def help_cache_path() -> Path:
    """Retorna o caminho padrao do cache local de ajuda do R."""
    return obter_diretorio_cache_auto_generator() / "help_cache.json"


def carregar_help_cache_local() -> dict[str, str]:
    """Carrega o cache local do help do R sem bloquear a interface."""
    cache_path = help_cache_path()
    if not cache_path.exists():
        return {}
    try:
        data = json.loads(cache_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return {}
    return data if isinstance(data, dict) else {}


def salvar_help_cache_local(cache: dict[str, str]) -> None:
    """Salva o cache local do help do R."""
    cache_path = help_cache_path()
    cache_path.parent.mkdir(parents=True, exist_ok=True)
    cache_path.write_text(
        json.dumps(cache, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )


def buscar_help_r_sync(pacote: str | None, func: str | None) -> str:
    """Consulta o help do R em modo sincrono para uso em worker de background."""
    if not pacote or not func:
        return ""
    chave = f"{pacote}::{func}"
    cache = carregar_help_cache_local()
    if chave in cache:
        return str(cache[chave]).strip()

    script = f"""
pkg <- "{pacote}"
suppressPackageStartupMessages(library(pkg, character.only=TRUE))
h <- help("{func}", package=pkg)
if (length(h) == 0) quit(status=1)
rd <- utils:::.getHelpFile(h)
txt <- tools::Rd2txt(rd)
lines <- trimws(as.character(txt))
lines <- lines[lines != ""]
cat(paste(lines[1:min(5, length(lines))], collapse="\\n"))
"""
    result = subprocess.run(
        [obter_executavel_rscript("rscript"), "-e", script],
        capture_output=True,
        text=True,
        timeout=10,
        env=construir_ambiente_r(),
        **_subprocess_sem_console_kwargs(),
    )
    if result.returncode != 0:
        return ""
    resumo = result.stdout.strip()
    if resumo:
        cache[chave] = resumo
        salvar_help_cache_local(cache)
    return resumo


def ler_funcoes_cache_auto(pacote: str) -> list[dict]:
    """Le o cache JSON de funcoes auto-geradas de um pacote."""
    cache_path = obter_diretorio_cache_auto_generator() / f"{pacote}.json"
    if not cache_path.exists():
        return []
    try:
        data = json.loads(cache_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return []
    funcoes = data.get("functions") if isinstance(data, dict) else []
    return funcoes if isinstance(funcoes, list) else []


class RHelpWorker(QObject):
    """Worker para carregar help do R em background."""

    finished = Signal(str, str)
    failed = Signal(str, str)

    def __init__(self, request_key: str, pacote: str, func: str) -> None:
        super().__init__()
        self._request_key = request_key
        self._pacote = pacote
        self._func = func

    def run(self) -> None:
        """Executa consulta ao help do R fora do thread da UI."""
        try:
            texto = buscar_help_r_sync(self._pacote, self._func)
            self.finished.emit(self._request_key, texto)
        except Exception as exc:
            self.failed.emit(self._request_key, str(exc))


class PackageSyncWorker(QObject):
    """Worker para sincronizar pacotes/blocos auto-gerados em background."""

    finished = Signal(object)
    failed = Signal(str)

    def __init__(self, loaded_packages: list[str], force: bool = False) -> None:
        super().__init__()
        self._loaded_packages = sorted({p for p in loaded_packages if p})
        self._force = force

    def run(self) -> None:
        """Consulta pacotes instalados e atualiza caches em background."""
        try:
            gerador = RBlockGenerator()
            installed_map = gerador.listar_pacotes_instalados_com_versao()
            removidos = [
                pacote for pacote in self._loaded_packages if pacote not in installed_map
            ]
            classes_map: dict[str, list[type]] = {}
            functions_map: dict[str, list[dict]] = {}
            falhas: list[str] = []

            for pacote in self._loaded_packages:
                if pacote not in installed_map:
                    continue
                try:
                    _, classes = gerador.gerar_blocos(pacote, force=self._force)
                    classes_map[pacote] = classes
                    functions_map[pacote] = ler_funcoes_cache_auto(pacote)
                except RuntimeError as exc:
                    removidos.append(pacote)
                    falhas.append(f"{pacote}: {exc}")

            self.finished.emit(
                {
                    "installed_map": installed_map,
                    "removed_packages": sorted(set(removidos)),
                    "classes_map": classes_map,
                    "functions_map": functions_map,
                    "failures": falhas,
                }
            )
        except Exception as exc:
            self.failed.emit(str(exc))

