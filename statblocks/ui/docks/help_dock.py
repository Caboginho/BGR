"""
Autor: George Silva Alves
Data: 21/03/2026
Descricao: Gerencia o dock de guia de uso e explicacoes do BGR.
"""

from __future__ import annotations

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QDockWidget, QPlainTextEdit


class HelpDockManager:
    """Centraliza a criacao do dock de ajuda contextual."""

    def __init__(self, window) -> None:
        self._window = window

    def init_help_panel(self) -> None:
        """Cria painel fixo com dicas detalhadas."""
        w = self._window
        dock = QDockWidget(w._tr("dock_guide"), w)
        dock.setObjectName("dock_guia_uso")
        dock.setAllowedAreas(Qt.RightDockWidgetArea)
        dock.setFeatures(QDockWidget.DockWidgetClosable | QDockWidget.DockWidgetMovable)
        w._dock_help = dock

        w._help_view = QPlainTextEdit()
        w._help_view.setReadOnly(True)
        w._help_view.setPlaceholderText(w._tr("placeholder_help"))

        dock.setWidget(w._help_view)
        w.addDockWidget(Qt.RightDockWidgetArea, dock)
