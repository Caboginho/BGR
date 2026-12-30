"""
Autor: George Silva Alves
Data: 21/03/2026
Descricao: Gerencia o dock de propriedades dos blocos do BGR.
"""

from __future__ import annotations

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QDockWidget

from NodeGraphQt import PropertiesBinWidget


class PropertiesDockManager:
    """Centraliza a criacao do dock de propriedades."""

    def __init__(self, window) -> None:
        self._window = window

    def init_properties_panel(self) -> None:
        """Cria painel para editar propriedades de blocos."""
        w = self._window
        dock = QDockWidget(w._tr("dock_properties"), w)
        dock.setObjectName("dock_propriedades")
        dock.setAllowedAreas(Qt.RightDockWidgetArea)
        dock.setFeatures(QDockWidget.DockWidgetClosable | QDockWidget.DockWidgetMovable)
        w._dock_properties = dock

        prop_widget = PropertiesBinWidget(node_graph=w.graph)
        prop_widget.set_limit(1)
        w.graph.add_properties_bin(prop_widget)
        w._prop_widget = prop_widget

        dock.setWidget(prop_widget)
        w.addDockWidget(Qt.RightDockWidgetArea, dock)
