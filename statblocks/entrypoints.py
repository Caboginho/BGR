"""
Autor: George Silva Alves
Data: 21/03/2026
Descricao: Ponto de compatibilidade para entrypoints e janelas legadas do BGR.
"""

from __future__ import annotations

import importlib
from collections.abc import Sequence

from PySide6.QtWidgets import QApplication


def _modulo_principal():
    """Importa de forma tardia o modulo principal canonico da aplicacao."""
    return importlib.import_module("statblocks.ui.main_window")


def obter_janela_principal():
    """Retorna a classe da janela principal canonica do BGR."""
    modulo = _modulo_principal()
    return getattr(modulo, "StatBlocksMainWindow")


def executar_app(argv: Sequence[str] | None = None) -> int:
    """Executa a aplicacao canonica do BGR mantendo compatibilidade com imports legados."""
    app = QApplication.instance()
    app_criado_aqui = app is None
    if app is None:
        app = QApplication(list(argv) if argv is not None else [])
    janela = obter_janela_principal()()
    janela.show()
    if not app_criado_aqui:
        return 0
    return int(app.exec())


__all__ = [
    "executar_app",
    "obter_janela_principal",
]
