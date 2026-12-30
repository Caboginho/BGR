"""
Autor: George Silva Alves
Data: 21/03/2026
Descricao: Gerencia a barra superior de acoes principais do BGR.
"""

from __future__ import annotations

from PySide6.QtCore import Qt
from PySide6.QtGui import QAction
from PySide6.QtWidgets import QToolBar


class TopActionsManager:
    """Centraliza a criacao da toolbar superior."""

    def __init__(self, window) -> None:
        self._window = window

    def init_top_actions(self) -> None:
        """Cria a barra superior com as acoes principais da aplicacao."""
        w = self._window
        toolbar = QToolBar(w._tr("toolbar_actions"), w)
        toolbar.setObjectName("toolbar_acoes")
        toolbar.setMovable(True)
        toolbar.setFloatable(True)
        w._toolbar_actions = toolbar

        acao_run = QAction(w._tr("run"), w)
        acao_run.triggered.connect(w._run_pipeline_clicked)

        acao_run_ate = QAction(w._tr("run_until_selected"), w)
        acao_run_ate.triggered.connect(w._executar_pipeline_ate_no_selecionado)

        acao_pause = QAction(w._tr("pause"), w)
        acao_pause.triggered.connect(w._pause_pipeline)

        acao_stop = QAction(w._tr("stop"), w)
        acao_stop.triggered.connect(w._stop_pipeline)

        acao_export = QAction(w._tr("export_repro_script"), w)
        acao_export.triggered.connect(w._export_service.exportar_r_reprodutivel)

        acao_abrir_dados_usuario = QAction(w._tr("open_user_data_folder"), w)
        acao_abrir_dados_usuario.triggered.connect(w._abrir_pasta_dados_usuario)

        toolbar.addAction(acao_run)
        toolbar.addAction(acao_run_ate)
        toolbar.addAction(acao_pause)
        toolbar.addAction(acao_stop)
        toolbar.addAction(acao_export)
        toolbar.addAction(acao_abrir_dados_usuario)

        w.addToolBar(Qt.TopToolBarArea, toolbar)
