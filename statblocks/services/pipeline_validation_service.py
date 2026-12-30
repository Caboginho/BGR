"""
Autor: George Silva Alves
Data: 22/03/2026
Descricao: Servico de validacao estrutural e semantica do pipeline do BGR.
"""

from __future__ import annotations

import re

import networkx as nx


class PipelineValidationService:
    """Centraliza validacoes de conexao, colunas e integridade do pipeline."""

    def __init__(self, window) -> None:
        self._window = window

    def infer_port_type(self, node: object, port: object, is_output: bool = False) -> str:
        """Infere o tipo logico de uma porta para validacao das conexoes."""
        w = self._window
        topo = w._pipeline_topology_service
        nome = topo.port_name(port)
        if nome in {"data", "left", "right"}:
            return "data"
        if nome == "plot":
            return "plot"
        if nome == "result":
            node_type = w._node_registry_service.tipo_no(node)
            if node_type:
                info = w._auto_node_info.get(node_type, {})
                categoria = (info.get("category") or "").lower()
                if categoria in {"transformacoes", "entradas"}:
                    return "data"
                if categoria == "graficos":
                    return "plot"
            return "result"
        return "unknown"

    def connection_valid(self, in_port: object, out_port: object) -> tuple[bool, str]:
        """Valida se uma conexao entre portas eh permitida."""
        in_node = getattr(in_port, "node", lambda: None)()
        out_node = getattr(out_port, "node", lambda: None)()
        in_tipo = self.infer_port_type(in_node, in_port, is_output=False)
        out_tipo = self.infer_port_type(out_node, out_port, is_output=True)

        if out_tipo != "data":
            return False, "Saidas do tipo 'result' ou 'plot' nao podem ser conectadas."
        if in_tipo != "data":
            return False, "Entradas devem receber dados (data)."
        return True, ""

    def connection_creates_cycle(self) -> bool:
        """Verifica se o estado atual do grafo possui ciclo."""
        w = self._window
        topo = w._pipeline_topology_service
        nodes = topo.coletar_nos_conectados()
        if not nodes:
            return False
        dag, _ = topo.build_dag(nodes)
        return not nx.is_directed_acyclic_graph(dag)

    def validate_plot_node(self, node: object) -> list[str]:
        """Valida colunas numericas/categoricas para blocos de grafico."""
        w = self._window
        perfil_ctx = w._data_context_service.perfil_colunas_contexto(node)
        if not perfil_ctx:
            return []
        numericas_list, categoricas_list, todas_list = perfil_ctx
        numericas = set(numericas_list)
        categoricas = set(categoricas_list)
        todas = set(todas_list)
        erros: list[str] = []

        def _is_num(col: str) -> bool:
            return (col in numericas) or (not numericas and col in todas)

        def _is_cat(col: str) -> bool:
            return (col in categoricas) or (not categoricas and col in todas)

        campos_combo = w._node_registry_service.campos_combo(
            node,
            auto_node_info=w._auto_node_info,
        )
        for prop, kind in campos_combo.items():
            valor = node.get_texto(prop)
            if not valor:
                continue
            rotulo = {
                "x": "X",
                "y": "Y",
                "labels": "labels",
                "values": "valores",
                "size": "Size",
                "column": "coluna",
                "group": "grupo",
            }.get(prop, prop)
            if kind == "numeric" and not _is_num(valor):
                erros.append(
                    f"{w._node_presentation_service.nome_exibicao_no(node)}: {rotulo} '{valor}' nao e numerica."
                )
            elif kind == "categorical" and not _is_cat(valor):
                erros.append(
                    f"{w._node_presentation_service.nome_exibicao_no(node)}: {rotulo} '{valor}' deveria ser categorica."
                )
            elif kind == "numeric_multi":
                for col in [c.strip() for c in valor.split(",") if c.strip()]:
                    if not _is_num(col):
                        erros.append(
                            f"{w._node_presentation_service.nome_exibicao_no(node)}: coluna '{col}' nao e numerica."
                        )
        return erros

    def validate_generic_columns(self, node: object) -> list[str]:
        """Valida se as colunas referenciadas existem no contexto atual."""
        w = self._window
        perfil_ctx = w._data_context_service.perfil_colunas_contexto(node)
        if not perfil_ctx:
            return []
        _, _, todas_list = perfil_ctx
        todas = set(todas_list)
        erros: list[str] = []

        def _check_cols(raw: str) -> None:
            if not raw:
                return
            cols = [c.strip() for c in raw.split(",") if c.strip()]
            for col in cols:
                col_limpo = col.replace("desc(", "").replace(")", "").strip()
                if col_limpo and col_limpo not in todas:
                    erros.append(
                        f"{w._node_presentation_service.nome_exibicao_no(node)}: coluna '{col_limpo}' nao existe."
                    )

        def _check_formula(raw: str) -> None:
            if not raw or "~" not in raw:
                return
            partes = raw.split("~", 1)
            tokens = []
            for parte in partes:
                tokens.extend(re.split(r"[+*:()\s-]+", parte))
            for token in tokens:
                col = token.strip().strip("`")
                if not col or col.replace(".", "", 1).isdigit():
                    continue
                if col not in todas:
                    erros.append(
                        f"{w._node_presentation_service.nome_exibicao_no(node)}: coluna '{col}' nao existe no contexto atual."
                    )

        regras = w._node_registry_service.regras_validacao(
            node,
            auto_node_info=w._auto_node_info,
        )
        for prop in regras.get("list_props", []):
            _check_cols(node.get_texto(prop))
        for prop in regras.get("single_props", []):
            valor = node.get_texto(prop)
            if valor and valor not in todas:
                erros.append(
                    f"{w._node_presentation_service.nome_exibicao_no(node)}: coluna '{valor}' nao existe."
                )
        for prop in regras.get("formula_props", []):
            _check_formula(node.get_texto(prop))
        return erros

    def validate_pipeline(self, nodes: list[object]) -> list[str]:
        """Executa todas as validacoes antes da execucao do pipeline."""
        w = self._window
        erros: list[str] = []
        dag, _ = w._pipeline_topology_service.build_dag(nodes)
        if not nx.is_directed_acyclic_graph(dag):
            erros.append("Ciclo detectado no pipeline. O fluxo precisa permanecer aciclico.")
        for node in nodes:
            if w._node_registry_service.tem_papel(node, "plot", auto_node_info=w._auto_node_info):
                erros.extend(self.validate_plot_node(node))
            erros.extend(self.validate_generic_columns(node))
        return erros
