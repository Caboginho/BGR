"""
Autor: George Silva Alves
Data: 21/03/2026
Descricao: Controlador do grafo visual e do estado de execucao no canvas do BGR.
"""

from __future__ import annotations

from contextlib import contextmanager
from pathlib import Path

from PySide6.QtCore import Qt
from PySide6.QtGui import QColor, QPainter, QPixmap


class GraphController:
    """Centraliza o estado visual e o bloqueio de edicao do grafo."""

    def __init__(self, window) -> None:
        self._window = window

    @contextmanager
    def suspender_atualizacoes_canvas(self):
        """Suspende repaints e reacoes do grafo durante operacoes em lote."""
        w = self._window
        contador = int(getattr(w, "_bulk_graph_update_depth", 0) or 0)
        w._bulk_graph_update_depth = contador + 1
        restaurar = contador == 0
        if restaurar:
            try:
                w.graph.blockSignals(True)
            except Exception:
                pass
            try:
                w.graph.widget.setUpdatesEnabled(False)
            except Exception:
                pass
            try:
                viewer = w.graph.viewer()
                viewer.setUpdatesEnabled(False)
            except Exception:
                pass
        try:
            yield
        finally:
            w._bulk_graph_update_depth = max(int(getattr(w, "_bulk_graph_update_depth", 1)) - 1, 0)
            if restaurar:
                try:
                    w.graph.blockSignals(False)
                except Exception:
                    pass
                try:
                    w.graph.widget.setUpdatesEnabled(True)
                except Exception:
                    pass
                try:
                    viewer = w.graph.viewer()
                    viewer.setUpdatesEnabled(True)
                    viewer.viewport().update()
                except Exception:
                    pass
                self.on_graph_changed()

    def set_active(self, ativo: bool) -> None:
        """Define modo ativo/inativo e atualiza o estado visual do grafo."""
        w = self._window
        w._is_active = ativo
        estado = w._tr("mode_active") if ativo else w._tr("mode_inactive")
        w.statusBar().showMessage(f"{w._tr('mode_prefix')} {estado}")
        if hasattr(w, "_mode_label"):
            w._mode_label.setText(f"{w._tr('mode_prefix')} {estado}")
        self.set_edit_lock(ativo)
        cor_ativo = (120, 200, 120, 255)
        cor_inativo = (80, 80, 80, 255)
        for node in w.graph.all_nodes():
            try:
                node.set_property("color", cor_ativo if ativo else cor_inativo, push_undo=False)
            except Exception:
                continue
        if ativo:
            if w._run_state not in {"running", "paused"}:
                self.apply_pipeline_visual_state("active")
        else:
            if w._run_state != "stopped":
                self.apply_pipeline_visual_state("inactive")

    def set_edit_lock(self, locked: bool) -> None:
        """Bloqueia ou libera a edicao dos blocos e das conexoes."""
        w = self._window
        w._edit_locked = locked
        if locked:
            w._locked_positions = {
                getattr(n, "id", ""): (n.get_property("pos") if hasattr(n, "get_property") else None)
                for n in w.graph.all_nodes()
            }
        else:
            w._locked_positions = {}
        if hasattr(w, "_blocks_list"):
            w._blocks_list.setEnabled(not locked)
        if hasattr(w, "_prop_widget"):
            w._prop_widget.setEnabled(not locked)
        topo = w._pipeline_topology_service
        for node in w.graph.all_nodes():
            for port in topo.iter_input_ports(node):
                try:
                    port.set_locked(locked, connected_ports=False, push_undo=False)
                except Exception:
                    pass
            for port in topo.iter_output_ports(node):
                try:
                    port.set_locked(locked, connected_ports=False, push_undo=False)
                except Exception:
                    pass

    def ensure_status_icons(self) -> None:
        """Gera os icones de status usados nos blocos do canvas."""
        w = self._window
        if w._status_icons:
            return
        icon_dir = Path("output") / "ui_icons"
        icon_dir.mkdir(parents=True, exist_ok=True)
        cores = {
            "inactive": (130, 130, 130),
            "active": (80, 200, 80),
            "running": (80, 200, 80),
            "paused": (230, 200, 40),
            "stopped": (220, 80, 80),
        }
        for key, (r, g, b) in cores.items():
            path_icon = icon_dir / f"status_{key}.png"
            if not path_icon.exists():
                pixmap = QPixmap(16, 16)
                pixmap.fill(Qt.transparent)
                painter = QPainter(pixmap)
                painter.setRenderHint(QPainter.Antialiasing)
                painter.setPen(Qt.NoPen)
                painter.setBrush(QColor(r, g, b))
                painter.drawEllipse(1, 1, 14, 14)
                painter.end()
                pixmap.save(str(path_icon))
            w._status_icons[key] = path_icon

    def iter_pipes(self):
        """Itera todas as conexoes do grafo para atualizacao visual."""
        w = self._window
        pipes = set()
        for node in w.graph.all_nodes():
            view = getattr(node, "view", None)
            if view is None:
                continue
            ports = list(getattr(view, "inputs", [])) + list(getattr(view, "outputs", []))
            for port in ports:
                for pipe in getattr(port, "connected_pipes", []):
                    pipes.add(pipe)
        return pipes

    def apply_pipeline_visual_state(self, state: str) -> None:
        """Aplica cor de conexoes e icone de status dos blocos."""
        w = self._window
        self.ensure_status_icons()
        w._run_state = state
        icon_path = w._status_icons.get(state) or w._status_icons.get("inactive")
        for node in w.graph.all_nodes():
            try:
                node.set_icon(str(icon_path))
            except Exception:
                continue
        if state in {"running", "paused"}:
            color = (90, 220, 90, 255) if state == "running" else (230, 200, 40, 255)
            for pipe in self.iter_pipes():
                try:
                    pipe.set_pipe_styling(color=color, width=3, style=0)
                except Exception:
                    continue
        else:
            for pipe in self.iter_pipes():
                try:
                    pipe.reset()
                except Exception:
                    continue

    def on_graph_changed(self, *args, **kwargs) -> None:
        """Reage a mudancas estruturais do grafo preservando o modo de edicao."""
        w = self._window
        if int(getattr(w, "_bulk_graph_update_depth", 0) or 0) > 0:
            return
        w._node_presentation_service.atualizar_nomes_dos_nos()
        for node in w.graph.all_nodes():
            w._configurar_widgets_embutidos_no(node)
        w._run_state = "inactive"
        self.set_active(False)
        w._atualizar_pipeline_viewer()
        if w._didactic_mode == "explicacao":
            w._didactic_mode_controller.atualizar_explicacao_pipeline_didatica()
