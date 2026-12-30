"""
Autor: George Silva Alves
Data: 21/03/2026
Descricao: Controla os modos didaticos e a explicacao textual do pipeline no BGR.
"""

from __future__ import annotations

import networkx as nx


class DidacticModeController:
    """Centraliza a mudanca de modo didatico da interface."""

    def __init__(self, window) -> None:
        self._window = window

    def definir_modo_didatico(self, modo: str) -> None:
        """Define e aplica o modo didatico de visualizacao."""
        w = self._window
        modo = (modo or "hibrido").strip().lower()
        if modo not in {"blocos", "hibrido", "codigo", "explicacao"}:
            modo = "hibrido"
        w._didactic_mode = modo
        if hasattr(w, "_acao_modo_blocos"):
            w._acao_modo_blocos.setChecked(modo == "blocos")
        if hasattr(w, "_acao_modo_hibrido"):
            w._acao_modo_hibrido.setChecked(modo == "hibrido")
        if hasattr(w, "_acao_modo_codigo"):
            w._acao_modo_codigo.setChecked(modo == "codigo")
        if hasattr(w, "_acao_modo_explicacao"):
            w._acao_modo_explicacao.setChecked(modo == "explicacao")
        self.aplicar_modo_didatico()
        w.statusBar().showMessage(w._tr("didactic_mode_set", mode=modo))

    def aplicar_modo_didatico(self) -> None:
        """Mostra ou oculta paineis conforme o modo didatico ativo."""
        w = self._window
        modo = w._didactic_mode
        docks = [
            getattr(w, "_dock_sidebar", None),
            getattr(w, "_dock_properties", None),
            getattr(w, "_dock_help", None),
            getattr(w, "_dock_dag", None),
            getattr(w, "_dock_bottom", None),
        ]
        for dock in docks:
            if dock is not None:
                dock.show()

        if modo == "blocos":
            if hasattr(w, "_dock_bottom"):
                w._dock_bottom.hide()
        elif modo == "codigo":
            if hasattr(w, "_dock_bottom"):
                w._dock_bottom.show()
            if hasattr(w, "_bottom_tabs"):
                w._bottom_tabs.setCurrentIndex(0)
            if hasattr(w, "_dock_sidebar"):
                w._dock_sidebar.hide()
        elif modo == "explicacao":
            if hasattr(w, "_bottom_tabs"):
                w._bottom_tabs.setCurrentIndex(0)
            self.atualizar_explicacao_pipeline_didatica()

    def atualizar_explicacao_pipeline_didatica(self) -> None:
        """Escreve uma explicacao passo a passo do pipeline atual na guia de uso."""
        w = self._window
        if not hasattr(w, "_help_view"):
            return
        if w._ui_language == "pt-BR":
            linhas = ["Modo Explicacao (passo a passo):", ""]
            msg_vazio = "- Nenhum pipeline conectado."
            msg_ciclo = "- Ciclo detectado: ajuste as conexoes."
        else:
            linhas = ["Explanation Mode (step by step):", ""]
            msg_vazio = "- No connected pipeline."
            msg_ciclo = "- Cycle detected: adjust the connections."

        nodes = w._pipeline_topology_service.coletar_nos_conectados()
        if not nodes:
            linhas.append(msg_vazio)
            w._help_view.setPlainText("\n".join(linhas))
            return
        dag, _ = w._pipeline_topology_service.build_dag(nodes)
        try:
            ordem = list(nx.topological_sort(dag))
        except nx.NetworkXUnfeasible:
            linhas.append(msg_ciclo)
            w._help_view.setPlainText("\n".join(linhas))
            return

        for idx, node in enumerate(ordem, start=1):
            nome = w._node_presentation_service.nome_exibicao_no(node)
            if getattr(node, "IS_TABLE_INPUT", False):
                texto = (
                    f"{idx}. {nome}: carrega dados de entrada."
                    if w._ui_language == "pt-BR"
                    else f"{idx}. {nome}: loads input data."
                )
            elif w._node_registry_service.tem_papel(node, "plot", auto_node_info=w._auto_node_info):
                texto = (
                    f"{idx}. {nome}: gera visualizacao (grafico)."
                    if w._ui_language == "pt-BR"
                    else f"{idx}. {nome}: generates a chart output."
                )
            elif w._node_registry_service.tem_papel(node, "stats", auto_node_info=w._auto_node_info):
                texto = (
                    f"{idx}. {nome}: executa analise estatistica."
                    if w._ui_language == "pt-BR"
                    else f"{idx}. {nome}: runs a statistical analysis."
                )
            elif w._node_registry_service.tem_papel(node, "table", auto_node_info=w._auto_node_info):
                texto = (
                    f"{idx}. {nome}: transforma ou prepara tabela."
                    if w._ui_language == "pt-BR"
                    else f"{idx}. {nome}: transforms or prepares tabular data."
                )
            else:
                texto = (
                    f"{idx}. {nome}: etapa de processamento."
                    if w._ui_language == "pt-BR"
                    else f"{idx}. {nome}: processing step."
                )
            linhas.append(texto)
        w._help_view.setPlainText("\n".join(linhas))
