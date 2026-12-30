"""
Autor: George Silva Alves
Data: 14/03/2026
Descricao: Execucao legado de scripts R.
"""

from __future__ import annotations

from pathlib import Path
import os
import subprocess
from statblocks.execution.r_runner import obter_executavel_rscript, construir_ambiente_r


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


def save_r_script(script: str, path: Path) -> None:
    """Salva o script R em disco."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(script, encoding="utf-8")


def run_r_script(path: Path) -> None:
    """Executa o script via Rscript e propaga erros."""
    if not path.exists():
        raise RuntimeError(f"R script not found: {path}")

    result = subprocess.run(
        [obter_executavel_rscript("rscript"), str(path)],
        capture_output=True,
        text=True,
        env=construir_ambiente_r(),
        **_subprocess_sem_console_kwargs(),
    )
    if result.returncode != 0:
        stderr = result.stderr.strip() or "Rscript failed with no error output."
        raise RuntimeError(stderr)
