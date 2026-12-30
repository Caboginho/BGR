"""
Autor: George Silva Alves
Data: 21/03/2026
Descricao: Gerencia o dock inferior de script, graficos, tabelas e logs do BGR.
"""

from __future__ import annotations

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QDockWidget,
    QHBoxLayout,
    QLabel,
    QPlainTextEdit,
    QPushButton,
    QTabWidget,
    QTableWidget,
    QVBoxLayout,
    QWidget,
)

from statblocks.ui.widgets import PreviewGraphicsView


class ResultsDockManager:
    """Centraliza a criacao e o comportamento do painel inferior de resultados."""

    def __init__(self, window) -> None:
        self._window = window

    def init_bottom_panel(self) -> None:
        """Cria o dock inferior com script, graficos, tabelas e logs."""
        w = self._window
        dock = QDockWidget("R Script + Previa", w)
        dock.setObjectName("dock_r_script_previa")
        dock.setAllowedAreas(Qt.BottomDockWidgetArea)
        dock.setFeatures(
            QDockWidget.DockWidgetClosable
            | QDockWidget.DockWidgetMovable
            | QDockWidget.DockWidgetFloatable
        )

        container = QWidget()
        layout = QVBoxLayout(container)
        layout.setContentsMargins(8, 6, 8, 6)
        layout.setSpacing(8)

        w._results_context_label = QLabel(w._tr("context_none"))

        tabs = QTabWidget()

        w.script_view = QPlainTextEdit()
        w.script_view.setReadOnly(True)
        w.script_view.setPlaceholderText(w._tr("placeholder_r_script"))
        tabs.addTab(w.script_view, w._tr("tab_r_script"))

        w._preview_view = PreviewGraphicsView()
        w._preview_view.setMinimumHeight(120)
        w._tab_index_graficos = tabs.addTab(w._preview_view, w._tr("tab_charts"))

        w._table_view = QTableWidget()
        w._table_view.setColumnCount(0)
        w._table_view.setRowCount(0)
        w._table_view.setAlternatingRowColors(True)
        w._tab_index_tabelas = tabs.addTab(w._table_view, w._tr("tab_tables"))

        w._log_view = QPlainTextEdit()
        w._log_view.setReadOnly(True)
        w._log_view.setPlaceholderText(w._tr("placeholder_logs"))
        w._tab_index_logs = tabs.addTab(w._log_view, w._tr("tab_logs"))

        w._bottom_tabs = tabs

        header_layout = QHBoxLayout()
        header_layout.setContentsMargins(0, 0, 0, 0)
        header_layout.setSpacing(6)
        header_layout.addWidget(w._results_context_label, 1)

        w._btn_results_maximize = QPushButton(w._tr("maximize_results"))
        w._btn_results_maximize.clicked.connect(w._maximize_bottom_results_panel)
        header_layout.addWidget(w._btn_results_maximize)

        w._btn_results_minimize = QPushButton(w._tr("minimize_results"))
        w._btn_results_minimize.clicked.connect(w._restore_bottom_results_panel)
        w._btn_results_minimize.setVisible(False)
        header_layout.addWidget(w._btn_results_minimize)

        layout.addLayout(header_layout)
        layout.addWidget(tabs, 1)

        dock.setWidget(container)
        dock.setMinimumHeight(140)
        w.addDockWidget(Qt.BottomDockWidgetArea, dock)
        w._dock_bottom = dock

    def maximize_bottom_results_panel(self) -> None:
        """Expande o painel inferior para ocupar a maior parte da janela."""
        w = self._window
        if w._results_panel_maximized:
            return
        w._results_panel_maximized = True
        if w.centralWidget() is not None:
            w.centralWidget().hide()
        for dock in (
            getattr(w, "_dock_sidebar", None),
            getattr(w, "_dock_properties", None),
            getattr(w, "_dock_help", None),
            getattr(w, "_dock_dag", None),
        ):
            if dock is not None:
                dock.hide()
        if hasattr(w, "_dock_bottom"):
            w._dock_bottom.setFloating(False)
            w._dock_bottom.show()
            w.resizeDocks([w._dock_bottom], [max(w.height() - 120, 400)], Qt.Vertical)
        if hasattr(w, "_btn_results_maximize"):
            w._btn_results_maximize.setVisible(False)
        if hasattr(w, "_btn_results_minimize"):
            w._btn_results_minimize.setVisible(True)
        w._set_status(w._tr("results_maximized"))

    def restore_bottom_results_panel(self) -> None:
        """Restaura o painel inferior ao layout padrao."""
        w = self._window
        if not w._results_panel_maximized:
            return
        w._results_panel_maximized = False
        if w.centralWidget() is not None:
            w.centralWidget().show()
        for dock in (
            getattr(w, "_dock_sidebar", None),
            getattr(w, "_dock_properties", None),
            getattr(w, "_dock_help", None),
            getattr(w, "_dock_dag", None),
            getattr(w, "_dock_bottom", None),
        ):
            if dock is not None:
                dock.setFloating(False)
                dock.show()
        w._organizar_docks_laterais()
        w._aplicar_proporcao_inicial_docks()
        if hasattr(w, "_btn_results_maximize"):
            w._btn_results_maximize.setVisible(True)
        if hasattr(w, "_btn_results_minimize"):
            w._btn_results_minimize.setVisible(False)
        w._set_status(w._tr("results_restored"))
