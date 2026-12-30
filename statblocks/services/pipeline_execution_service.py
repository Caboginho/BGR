"""
Autor: George Silva Alves
Data: 21/03/2026
Descricao: Servico de orquestracao de execucao do pipeline do BGR.
"""

from __future__ import annotations

from pathlib import Path

import networkx as nx
from PySide6.QtWidgets import QMessageBox


class PipelineExecutionService:
    """Centraliza execucao do pipeline, processos R e instalacao de dependencias."""

    def __init__(self, window) -> None:
        self._window = window

    def coletar_subgrafo_ate_no(self, target_node: object) -> list[object]:
        """Coleta o subgrafo necessario para executar ate o no alvo."""
        w = self._window
        topo = w._pipeline_topology_service
        nodes = topo.coletar_nos_conectados()
        if not nodes:
            return []
        dag, _ = topo.build_dag(nodes)
        if target_node not in dag:
            return []
        sub_nodes = list(nx.ancestors(dag, target_node)) + [target_node]
        sub_dag = dag.subgraph(sub_nodes)
        return list(nx.topological_sort(sub_dag))

    def run_pipeline_clicked(self) -> None:
        """Dispara a execucao completa do pipeline."""
        w = self._window
        if w._r_running:
            QMessageBox.information(w, w._tr("pipeline_title"), w._tr("pipeline_already_running"))
            return
        self.executar_pipeline()

    def executar_pipeline_ate_no_selecionado(self) -> None:
        """Executa somente o trecho do pipeline ate o no selecionado."""
        w = self._window
        if w._r_running:
            QMessageBox.information(w, w._tr("pipeline_title"), w._tr("pipeline_already_running"))
            return
        selecionados = w.graph.selected_nodes()
        if not selecionados:
            QMessageBox.warning(w, w._tr("pipeline_title"), w._tr("pipeline_select_node"))
            return
        sub_nodes = self.coletar_subgrafo_ate_no(selecionados[0])
        if not sub_nodes:
            QMessageBox.warning(w, w._tr("pipeline_title"), w._tr("pipeline_subgraph_error"))
            return
        self.executar_pipeline_com_nos(
            sub_nodes,
            w._node_presentation_service.nome_exibicao_no(selecionados[0]),
        )

    def executar_pipeline(self) -> None:
        """Gera pipeline.R e executa via QProcess."""
        w = self._window
        self.executar_pipeline_com_nos(w._pipeline_topology_service.coletar_nos_conectados())

    def executar_pipeline_com_nos(self, nodes: list[object], alvo_nome: str | None = None) -> None:
        """Executa um conjunto de nos conectado e ordenado."""
        w = self._window
        if not nodes:
            QMessageBox.warning(w, w._tr("pipeline_title"), w._tr("pipeline_no_nodes"))
            return
        w._atualizar_pipeline_viewer()

        erros_validacao = w._pipeline_validation_service.validate_pipeline(nodes)
        if erros_validacao:
            w._results_controller.mostrar_erros_pipeline(erros_validacao)
            return
        topo = w._pipeline_topology_service
        dag_exec, _ = topo.build_dag(nodes)
        componentes = topo.componentes_independentes(dag_exec)
        w._paused = False
        w._set_edit_lock(True)
        w._apply_pipeline_visual_state("running")
        w._plot_output_map = {}
        w._table_output_map = {}
        w._stats_output_map = {}
        if hasattr(w, "_preview_view"):
            if alvo_nome:
                w._preview_view.set_message(w._tr("running_pipeline_until", target=alvo_nome))
            else:
                w._preview_view.set_message(w._tr("running_pipeline"))

        script_pdf, erros = w._pipeline.gerar_script(nodes, plot_device="pdf")
        if erros:
            w._results_controller.mostrar_erros_pipeline(erros)
            return
        script_pdf = w._r_runtime_service.injetar_libraries_automaticas(script_pdf, nodes)
        script_pdf = w._formatar_script_r(script_pdf)

        script_path = Path("output") / "pipeline.R"
        w._pipeline.salvar_script(script_path, script_pdf)
        w.script_view.setPlainText(script_pdf)

        w._r_running = True
        if alvo_nome:
            w.statusBar().showMessage(w._tr("running_pdf_until", target=alvo_nome))
        elif len(componentes) > 1:
            w.statusBar().showMessage(w._tr("running_pdf_components", count=len(componentes)))
        else:
            w.statusBar().showMessage(w._tr("running_pdf"))

        def _apos_pdf() -> None:
            w._preview_service.gerar_preview_png(nodes)

        self.start_r_process(script_path, _apos_pdf, clear_log=True, script_text=script_pdf)

    def start_r_process(self, script_path: Path, on_finish, clear_log: bool = True, script_text: str | None = None) -> None:
        """Inicia o Rscript em modo nao bloqueante."""
        self._window._r_runtime_service.start_r_process(
            script_path,
            on_finish,
            clear_log=clear_log,
            script_text=script_text,
        )
