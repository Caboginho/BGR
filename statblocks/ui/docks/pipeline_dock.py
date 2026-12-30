"""
Autor: George Silva Alves
Data: 21/03/2026
Descricao: Gerencia o dock de visualizacao textual do DAG do BGR.
"""

from __future__ import annotations

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QDockWidget, QPlainTextEdit


class PipelineDockManager:
    """Centraliza a criacao do dock de visualizacao do pipeline."""

    def __init__(self, window) -> None:
        self._window = window

    def init_pipeline_viewer(self) -> None:
        """Cria um painel simples para visualizar o DAG."""
        w = self._window
        dock = QDockWidget(w._tr("dock_pipeline"), w)
        dock.setObjectName("dock_pipeline_dag")
        dock.setAllowedAreas(Qt.RightDockWidgetArea)
        dock.setFeatures(QDockWidget.DockWidgetClosable | QDockWidget.DockWidgetMovable)
        w._dock_dag = dock

        w._dag_view = QPlainTextEdit()
        w._dag_view.setReadOnly(True)
        w._dag_view.setPlaceholderText(w._tr("placeholder_dag"))

        dock.setWidget(w._dag_view)
        w.addDockWidget(Qt.RightDockWidgetArea, dock)
