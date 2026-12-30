"""
Autor: George Silva Alves
Data: 22/03/2026
Descricao: Centraliza o bootstrap visual do NodeGraphQt e o pan do canvas.
"""

from __future__ import annotations

from PySide6.QtCore import QEvent, QObject, QPoint, Qt, QTimer
from PySide6.QtWidgets import QComboBox


class NodeGraphBootstrapManager(QObject):
    """Configura sinais do grafo e a interacao visual do canvas."""

    def __init__(self, window) -> None:
        super().__init__(window)
        self._window = window
        self._canvas_view = None
        self._canvas_viewport = None
        self._canvas_pan_ativo = False
        self._canvas_pan_ultima_pos = QPoint()

    def configure(self) -> None:
        """Liga sinais do grafo e instala filtros do canvas."""
        w = self._window
        graph = w.graph
        graph.property_changed.connect(w._on_property_changed)
        graph.node_selected.connect(w._on_node_selected)
        graph.node_selection_changed.connect(w._on_node_selection_changed)
        graph.node_created.connect(w._graph_controller.on_graph_changed)
        graph.nodes_deleted.connect(w._graph_controller.on_graph_changed)
        graph.port_connected.connect(w._on_port_connected)
        graph.port_disconnected.connect(w._graph_controller.on_graph_changed)
        self._configurar_interacao_canvas()

    def instalar_filtro_combo(self, combo: QComboBox) -> None:
        """Instala o filtro que eleva popups de combo acima do canvas."""
        if combo.property("statblocks_combo_configured"):
            return
        combo.installEventFilter(self)
        combo.setProperty("statblocks_combo_configured", True)

    def _configurar_interacao_canvas(self) -> None:
        """Configura mouse no canvas: direito move tela, esquerdo move/seleciona blocos."""
        try:
            self._canvas_view = self._window.graph.viewer()
        except Exception:
            self._canvas_view = None
            self._canvas_viewport = None
            return
        if self._canvas_view is None:
            self._canvas_viewport = None
            return
        self._canvas_view.setContextMenuPolicy(Qt.NoContextMenu)
        self._canvas_viewport = self._canvas_view.viewport()
        if self._canvas_viewport is not None:
            self._canvas_viewport.installEventFilter(self)

    def eventFilter(self, watched, event):
        """Permite pan com botao direito no canvas e eleva popups de combo."""
        if watched is self._canvas_viewport and self._canvas_view is not None:
            event_type = event.type()
            if event_type == QEvent.MouseButtonPress and event.button() == Qt.RightButton:
                self._canvas_pan_ativo = True
                self._canvas_pan_ultima_pos = event.position().toPoint()
                self._canvas_view.viewport().setCursor(Qt.ClosedHandCursor)
                event.accept()
                return True

            if event_type == QEvent.MouseMove and self._canvas_pan_ativo:
                pos = event.position().toPoint()
                delta = pos - self._canvas_pan_ultima_pos
                self._canvas_pan_ultima_pos = pos
                h_bar = self._canvas_view.horizontalScrollBar()
                v_bar = self._canvas_view.verticalScrollBar()
                h_bar.setValue(h_bar.value() - delta.x())
                v_bar.setValue(v_bar.value() - delta.y())
                event.accept()
                return True

            if event_type == QEvent.MouseButtonRelease and event.button() == Qt.RightButton:
                self._canvas_pan_ativo = False
                self._canvas_view.viewport().setCursor(Qt.ArrowCursor)
                event.accept()
                return True

            if event_type == QEvent.ContextMenu:
                event.accept()
                return True

        if isinstance(watched, QComboBox):
            if event.type() in {QEvent.MouseButtonPress, QEvent.KeyPress, QEvent.FocusIn}:
                QTimer.singleShot(0, lambda combo=watched: self._window._properties_controller.elevar_popup_combo(combo))

        return super().eventFilter(watched, event)
