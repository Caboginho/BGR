"""
Autor: George Silva Alves
Data: 21/03/2026
Descricao: Servicos de bootstrap, diagnostico e processo para inicializacao do BGR.
"""

from __future__ import annotations

import os
import subprocess
import sys
import traceback

from datetime import datetime

from PySide6.QtCore import QProcess

from .user_data_service import diretorio_base_execucao_global


def registrar_falha_fatal(exc_type, exc_value, exc_traceback) -> None:
    """Registra falhas nao tratadas em arquivo externo para diagnostico."""
    if issubclass(exc_type, KeyboardInterrupt):
        sys.__excepthook__(exc_type, exc_value, exc_traceback)
        return
    try:
        logs_dir = diretorio_base_execucao_global() / "dados_usuario" / "logs"
        logs_dir.mkdir(parents=True, exist_ok=True)
        log_path = logs_dir / "falha_fatal.log"
        texto = "".join(traceback.format_exception(exc_type, exc_value, exc_traceback))
        log_path.write_text(
            f"[{datetime.now().isoformat()}]\n{texto}\n",
            encoding="utf-8",
        )
    except Exception:
        pass
    sys.__excepthook__(exc_type, exc_value, exc_traceback)


def registrar_trilha_startup(mensagem: str) -> None:
    """Registra etapas do startup para diagnostico em maquinas onde o app fecha sozinho."""
    try:
        logs_dir = diretorio_base_execucao_global() / "dados_usuario" / "logs"
        logs_dir.mkdir(parents=True, exist_ok=True)
        trilha = logs_dir / "startup_trace.log"
        with trilha.open("a", encoding="utf-8") as arquivo:
            arquivo.write(f"[{datetime.now().isoformat()}] {mensagem}\n")
    except Exception:
        pass


def subprocess_sem_console_kwargs() -> dict[str, object]:
    """Retorna argumentos para impedir a abertura de consoles no Windows."""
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


def ocultar_console_qprocess(process: QProcess) -> None:
    """Configura o QProcess para nao abrir janela de console no Windows."""
    if os.name != "nt" or not hasattr(process, "setCreateProcessArgumentsModifier"):
        return
    create_no_window = int(getattr(subprocess, "CREATE_NO_WINDOW", 0) or 0x08000000)
    startf_use_show_window = int(getattr(subprocess, "STARTF_USESHOWWINDOW", 0) or 1)

    def _modifier(args) -> None:
        try:
            args.flags |= create_no_window
            args.startupInfo.dwFlags |= startf_use_show_window
            args.startupInfo.wShowWindow = 0
        except Exception:
            pass

    try:
        process.setCreateProcessArgumentsModifier(_modifier)
    except Exception:
        pass
