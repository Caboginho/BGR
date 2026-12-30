"""
Autor: George Silva Alves
Data: 21/03/2026
Descricao: Servico de persistencia de projetos e templates do BGR.
"""

from __future__ import annotations

import json
from pathlib import Path

from PySide6.QtWidgets import QFileDialog, QInputDialog, QMessageBox


class ProjectService:
    """Centraliza criacao, abertura e salvamento de projetos do BGR."""

    def __init__(self, window) -> None:
        self._window = window

    def _tipos_nos_em_sessao(self, path: str) -> list[str]:
        """Extrai tipos de no de um arquivo de sessao para pre-registro lazy."""
        try:
            dados = json.loads(Path(path).read_text(encoding="utf-8"))
        except Exception:
            return []
        candidatos: list[str] = []
        pilha = [dados]
        while pilha:
            atual = pilha.pop()
            if isinstance(atual, dict):
                for chave, valor in atual.items():
                    if chave in {"type_", "node_type", "type"} and isinstance(valor, str) and valor.startswith("statblocks."):
                        candidatos.append(valor)
                    else:
                        pilha.append(valor)
            elif isinstance(atual, list):
                pilha.extend(atual)
        return list(dict.fromkeys(candidatos))

    def novo_projeto(self) -> None:
        """Limpa o grafo atual."""
        w = self._window
        with w._graph_controller.suspender_atualizacoes_canvas():
            w.graph.clear_session()
        w.script_view.clear()
        w._execution_artifact_service.resetar_cache_execucao()
        if hasattr(w, "_preview_view"):
            w._preview_view.set_message(w._tr("placeholder_plot"))
        if hasattr(w, "_table_view"):
            w._table_view.clear()
            w._table_view.setRowCount(0)
            w._table_view.setColumnCount(0)
        w._atualizar_pipeline_viewer()

    def abrir_pipeline(self) -> None:
        """Carrega um pipeline salvo."""
        w = self._window
        path, _ = QFileDialog.getOpenFileName(
            w,
            w._tr("open_pipeline_title"),
            str(Path.cwd()),
            "Pipeline (*.statblocks *.json)",
        )
        if not path:
            return
        try:
            w._package_service.garantir_tipos_auto_registrados(self._tipos_nos_em_sessao(path))
            with w._graph_controller.suspender_atualizacoes_canvas():
                w.graph.load_session(path)
            w._atualizar_pipeline_viewer()
        except Exception as exc:
            QMessageBox.critical(w, w._tr("open_pipeline_title"), str(exc))

    def salvar_pipeline(self) -> None:
        """Salva o pipeline atual."""
        w = self._window
        atual = ""
        if hasattr(w.graph, "current_session"):
            atual = w.graph.current_session() or ""
        if not atual:
            self.salvar_pipeline_como()
            return
        try:
            w.graph.save_session(atual)
        except Exception as exc:
            QMessageBox.critical(w, w._tr("save_pipeline_title"), str(exc))

    def salvar_pipeline_como(self) -> None:
        """Salva o pipeline em um novo arquivo."""
        w = self._window
        path, _ = QFileDialog.getSaveFileName(
            w,
            w._tr("save_pipeline_title"),
            str(w._diretorio_projetos_usuario() / "pipeline.statblocks"),
            "Pipeline (*.statblocks *.json)",
        )
        if not path:
            return
        try:
            w.graph.save_session(path)
        except Exception as exc:
            QMessageBox.critical(w, w._tr("save_pipeline_title"), str(exc))

    def salvar_template_pipeline(self) -> None:
        """Salva o pipeline atual como template reutilizavel."""
        w = self._window
        nome, ok = QInputDialog.getText(w, w._tr("save_template_title"), w._tr("template_name_prompt"))
        if not ok:
            return
        nome = (nome or "").strip()
        if not nome:
            return
        templates_dir = Path("templates")
        templates_dir.mkdir(parents=True, exist_ok=True)
        destino = templates_dir / f"{nome}.statblocks"
        try:
            w.graph.save_session(str(destino))
            QMessageBox.information(w, w._tr("save_template_title"), w._tr("template_saved", path=destino))
        except Exception as exc:
            QMessageBox.critical(w, w._tr("save_template_title"), str(exc))

    def abrir_template_pipeline(self) -> None:
        """Abre um template salvo previamente."""
        w = self._window
        templates_dir = Path("templates")
        templates_dir.mkdir(parents=True, exist_ok=True)
        path, _ = QFileDialog.getOpenFileName(
            w,
            w._tr("open_template_title"),
            str(templates_dir.resolve()),
            "Template (*.statblocks *.json)",
        )
        if not path:
            return
        try:
            w._package_service.garantir_tipos_auto_registrados(self._tipos_nos_em_sessao(path))
            with w._graph_controller.suspender_atualizacoes_canvas():
                w.graph.load_session(path)
            w._atualizar_pipeline_viewer()
            w._set_active(False)
        except Exception as exc:
            QMessageBox.critical(w, w._tr("open_template_title"), str(exc))
