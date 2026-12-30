"""
Autor: George Silva Alves
Data: 23/03/2026
Descricao: Servico de contexto de dados, profiling e preenchimento contextual de blocos.
"""

from __future__ import annotations

import csv
import re
from pathlib import Path

import networkx as nx
import pandas as pd

from statblocks.blocks.transform.mutate import MutateNode
from statblocks.blocks.transform.pivot_longer import PivotLongerNode
from statblocks.blocks.transform.select_columns import SelectColumnsNode


def _is_number(value: str) -> bool:
    """Indica se um texto pode ser interpretado como numero."""
    try:
        float(str(value).strip())
        return True
    except Exception:
        return False


class DataContextService:
    """Centraliza contexto tabular, heuristicas de colunas e autofill dos blocos."""

    def __init__(self, window) -> None:
        self._window = window

    def invalidar_perfis(self) -> None:
        """Limpa o cache de perfis tabulares calculados na sessao."""
        self._window._table_profiles.clear()

    def profiling_csv(self, path: Path, delimiter: str = ",", max_rows: int = 2000) -> dict:
        """Analisa arquivo texto para identificar colunas numericas/categoricas."""
        totals: dict[str, int] = {}
        numeric_counts: dict[str, int] = {}

        with path.open("r", encoding="utf-8", errors="ignore", newline="") as f:
            reader = csv.DictReader(f, delimiter=delimiter)
            for idx, row in enumerate(reader):
                if idx >= max_rows:
                    break
                for col, value in row.items():
                    if col is None:
                        continue
                    value = (value or "").strip()
                    totals[col] = totals.get(col, 0) + 1
                    if value and _is_number(value):
                        numeric_counts[col] = numeric_counts.get(col, 0) + 1

        numericas: list[str] = []
        categoricas: list[str] = []
        for col, total in totals.items():
            num = numeric_counts.get(col, 0)
            ratio = num / total if total else 0
            if ratio >= 0.5 or num >= 50:
                numericas.append(col)
            else:
                categoricas.append(col)

        todas = list(totals.keys())
        return {"numericas": numericas, "categoricas": categoricas, "todas": todas}

    def profiling_df(self, df: pd.DataFrame) -> dict:
        """Analisa um DataFrame para identificar colunas numericas/categoricas."""
        w = self._window
        perfil = w._data_profiler.profile(df)
        numericas = [str(c) for c in perfil.get("numericas", [])]
        categoricas = [str(c) for c in perfil.get("categoricas", [])]
        todas = [str(c) for c in df.columns]
        perfil["todas"] = todas
        perfil["numericas"] = numericas
        perfil["categoricas"] = categoricas
        return perfil

    def perfil_para_no_table(self, node: object) -> dict | None:
        """Gera ou retorna perfil de colunas para um no de entrada."""
        w = self._window
        caminho = ""
        if hasattr(node, "get_texto"):
            caminho = node.get_texto("file_path")
        if not caminho:
            return None
        path = w._preview_service.resolver_caminho_entrada(caminho)
        if path is None or not path.exists():
            return None

        params = [
            node.get_texto(prop)
            for prop in w._node_registry_service.props_cache_perfil(
                node,
                auto_node_info=w._auto_node_info,
            )
        ]

        key = f"{node.__class__.__name__}|{path}|{'|'.join(params)}"
        if key not in w._table_profiles:
            df = w._preview_service.ler_dataframe_preview(node)
            if df is None:
                return None
            w._table_profiles[key] = self.profiling_df(df)
        return w._table_profiles.get(key)

    def encontrar_input_table(self, node: object, nodes: list[object]) -> object | None:
        """Encontra o no de entrada (tabela) mais proximo."""
        if getattr(node, "IS_TABLE_INPUT", False):
            return node
        w = self._window
        dag, _ = w._pipeline_topology_service.build_dag(nodes)
        if node not in dag:
            return None
        for ancestor in nx.ancestors(dag, node):
            if getattr(ancestor, "IS_TABLE_INPUT", False):
                return ancestor
        return None

    def encontrar_select_columns(self, node: object, nodes: list[object]) -> object | None:
        """Encontra o ultimo Select Columns no caminho ate o no atual."""
        w = self._window
        dag, _ = w._pipeline_topology_service.build_dag(nodes)
        if node not in dag:
            return None
        ancestrais = nx.ancestors(dag, node)
        if not ancestrais:
            return None
        ordem = list(nx.topological_sort(dag))
        candidatos = [
            n
            for n in ordem
            if n in ancestrais
            and w._node_registry_service.esta_em_grupo(
                n,
                "select_columns",
                auto_node_info=w._auto_node_info,
            )
        ]
        if candidatos:
            return candidatos[-1]
        return None

    def extrair_colunas_mutate(self, expression: str) -> list[str]:
        """Extrai nomes de colunas criadas por mutate a partir da expressao."""
        if not expression:
            return []
        partes: list[str] = []
        atual: list[str] = []
        profundidade = 0
        for ch in expression:
            if ch == "(":
                profundidade += 1
            elif ch == ")" and profundidade > 0:
                profundidade -= 1
            if ch == "," and profundidade == 0:
                trecho = "".join(atual).strip()
                if trecho:
                    partes.append(trecho)
                atual = []
                continue
            atual.append(ch)
        trecho = "".join(atual).strip()
        if trecho:
            partes.append(trecho)

        encontrados: list[str] = []
        for parte in partes:
            lhs, sep, _rhs = parte.partition("=")
            if not sep:
                continue
            nome = lhs.strip()
            if re.match(r"^[A-Za-z_][A-Za-z0-9._]*$", nome):
                encontrados.append(nome)
        return encontrados

    def perfil_colunas_contexto(self, node: object) -> tuple[list[str], list[str], list[str]] | None:
        """Retorna listas de colunas (numericas, categoricas, todas) no contexto do no."""
        w = self._window
        topo = w._pipeline_topology_service
        nodes = topo.coletar_nos_conectados()
        table_node = self.encontrar_input_table(node, nodes)
        if not table_node:
            return None
        perfil = self.perfil_para_no_table(table_node)
        if not perfil:
            return None
        numericas = list(perfil.get("numericas", []))
        categoricas = list(perfil.get("categoricas", []))
        todas = list(perfil.get("todas", []))
        if not todas:
            todas = list(dict.fromkeys(numericas + categoricas))
        dag, _ = topo.build_dag(nodes)
        if node not in dag:
            return numericas, categoricas, todas
        return self.aplicar_transformacoes_ao_contexto(node, dag, numericas, categoricas, todas)

    def aplicar_transformacoes_ao_contexto(
        self,
        node: object,
        dag: nx.DiGraph,
        numericas: list[str],
        categoricas: list[str],
        todas: list[str],
    ) -> tuple[list[str], list[str], list[str]]:
        """Aplica heuristicas de transformacao para atualizar o contexto de colunas."""
        w = self._window
        ordem = list(nx.topological_sort(dag))
        ancestrais = set(nx.ancestors(dag, node)) | {node}
        for atual in ordem:
            if atual not in ancestrais:
                continue
            if isinstance(atual, SelectColumnsNode):
                cols_raw = atual.get_texto("columns")
                cols = [c.strip() for c in (cols_raw or "").split(",") if c.strip()]
                if cols:
                    todas = cols
                    numericas = [c for c in numericas if c in cols]
                    categoricas = [c for c in categoricas if c in cols]
            elif isinstance(atual, MutateNode):
                for col in self.extrair_colunas_mutate(atual.get_texto("expression")):
                    if col not in todas:
                        todas.append(col)
                    if col not in numericas:
                        numericas.append(col)
            elif isinstance(atual, PivotLongerNode):
                names_to = (atual.get_texto("names_to") or "").strip().strip("\"'")
                values_to = (atual.get_texto("values_to") or "").strip().strip("\"'")
                if names_to and names_to not in todas:
                    todas.append(names_to)
                if values_to and values_to not in todas:
                    todas.append(values_to)
                if names_to and names_to not in categoricas:
                    categoricas.append(names_to)
                if values_to and values_to not in numericas:
                    numericas.append(values_to)
        todas = list(dict.fromkeys(todas))
        numericas = [c for c in dict.fromkeys(numericas) if c in todas]
        categoricas = [c for c in dict.fromkeys(categoricas) if c in todas]
        return numericas, categoricas, todas

    def autofill_plot_params(self, node: object) -> None:
        """Preenche parametros de grafico automaticamente quando estiver vazio."""
        w = self._window
        perfil_ctx = self.perfil_colunas_contexto(node)
        if not perfil_ctx:
            return
        numericas, categoricas, _ = perfil_ctx

        def _set_if_empty(prop: str, value: str) -> None:
            if hasattr(node, "get_texto") and not node.get_texto(prop):
                node.set_property(prop, value, push_undo=False)

        campos_combo = w._node_registry_service.campos_combo(
            node,
            auto_node_info=w._auto_node_info,
        )
        idx_numerico = 0
        idx_categorico = 0
        for prop, kind in campos_combo.items():
            if kind == "numeric":
                if numericas:
                    alvo = numericas[min(idx_numerico, len(numericas) - 1)]
                    _set_if_empty(prop, alvo)
                    idx_numerico += 1
            elif kind == "categorical":
                if categoricas:
                    alvo = categoricas[min(idx_categorico, len(categoricas) - 1)]
                    _set_if_empty(prop, alvo)
                    idx_categorico += 1
            elif kind == "numeric_multi" and numericas:
                _set_if_empty(prop, ",".join(numericas[:4]))

    def set_combo_items(self, node: object, prop: str, items: list[str]) -> None:
        """Atualiza itens de um combo no no, preservando valor atual."""
        w = self._window
        w._configurar_widgets_embutidos_no(node)
        if not hasattr(node, "get_widget"):
            return
        widget = node.get_widget(prop)
        if widget is None or not hasattr(widget, "set_value"):
            return
        atual = node.get_texto(prop) if hasattr(node, "get_texto") else ""
        props_exemplo = getattr(node, "_example_props", {})
        desejado = atual or str(props_exemplo.get(prop, "") or "").strip()
        valores = [""] + items
        try:
            widget.set_value(valores)
        except Exception:
            return
        w._properties_controller.sincronizar_combo_painel_propriedades(node, prop, items)
        if desejado and desejado in items:
            try:
                node.set_property(prop, desejado, push_undo=False)
            except Exception:
                pass
        elif desejado and desejado not in items:
            try:
                node.set_property(prop, "", push_undo=False)
            except Exception:
                pass

    def atualizar_combos_para_no(self, node: object) -> None:
        """Atualiza combos de colunas conforme o perfil do dataset."""
        w = self._window
        perfil_ctx = self.perfil_colunas_contexto(node)
        if not perfil_ctx:
            return
        numericas, categoricas, todas = perfil_ctx

        def _ordenar(prioritarias: list[str]) -> list[str]:
            return list(dict.fromkeys(prioritarias + [c for c in todas if c not in prioritarias]))

        campos_combo = w._node_registry_service.campos_combo(
            node,
            auto_node_info=w._auto_node_info,
        )
        for prop, kind in campos_combo.items():
            if kind == "numeric":
                self.set_combo_items(node, prop, _ordenar(numericas))
            elif kind == "categorical":
                self.set_combo_items(node, prop, _ordenar(categoricas))
            elif kind == "numeric_multi":
                self.set_combo_items(node, prop, _ordenar(numericas))

    def atualizar_combos_para_todos(self) -> None:
        """Atualiza combos para todos os nos do grafo."""
        w = self._window
        topo = w._pipeline_topology_service
        selecionados = set(w.graph.selected_nodes())
        for node in w.graph.all_nodes():
            if (
                node not in selecionados
                and not getattr(node, "IS_TABLE_INPUT", False)
                and not topo.no_tem_conexao(node)
            ):
                continue
            self.atualizar_combos_para_no(node)
