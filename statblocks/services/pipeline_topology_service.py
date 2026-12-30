"""
Autor: George Silva Alves
Data: 23/03/2026
Descricao: Servico de topologia, DAG e utilitarios de portas do canvas.
"""

from __future__ import annotations

import networkx as nx

from statblocks.services.nodegraph_port_service import NodeGraphPortService


class PipelineTopologyService:
    """Centraliza utilitarios de portas, DAG e visualizacao textual do pipeline."""

    def __init__(self, window) -> None:
        self._window = window
        self._ports = NodeGraphPortService()

    def formatar_script_r(self, script: str) -> str:
        """Formata o script R de forma simples e legivel."""
        linhas = [ln.rstrip() for ln in script.splitlines()]
        out: list[str] = []
        blank = False
        for ln in linhas:
            if ln.strip() == "":
                if not blank:
                    out.append("")
                blank = True
            else:
                out.append(ln)
                blank = False
        return "\n".join(out).strip() + "\n"

    def coletar_nos_conectados(self) -> list[object]:
        """Retorna somente nos que possuem pelo menos uma conexao."""
        w = self._window
        conectados: list[object] = []
        for node in w.graph.all_nodes():
            if self.no_tem_conexao(node):
                conectados.append(node)
        return conectados

    def no_tem_conexao(self, node: object) -> bool:
        """Verifica se um no possui alguma porta conectada."""
        for port in self.iter_input_ports(node):
            if self.porta_conectada(port):
                return True
        for port in self.iter_output_ports(node):
            if self.porta_conectada(port):
                return True
        return False

    def porta_conectada(self, port: object) -> bool:
        """Indica se uma porta possui conexoes ativas."""
        return self._ports.port_connected(port)

    def conexoes_porta(self, port: object):
        """Retorna a lista de conexoes de uma porta."""
        return self._ports.connected_ports(port)

    def port_node(self, port: object):
        """Retorna o no associado a uma porta."""
        return self._ports.port_node(port)

    def port_name(self, port: object) -> str:
        """Retorna o nome logico de uma porta com compatibilidade entre APIs."""
        return self._ports.port_name(port)

    def iter_input_ports(self, node: object):
        """Itera portas de entrada com compatibilidade."""
        return self._ports.iter_input_ports(node)

    def iter_output_ports(self, node: object):
        """Itera portas de saida com compatibilidade."""
        return self._ports.iter_output_ports(node)

    def build_dag(self, nodes: list[object]) -> tuple[nx.DiGraph, list[tuple[object, object]]]:
        """Constroi um DAG simples a partir das conexoes do grafo."""
        edges = []
        for node in nodes:
            for port in self.iter_input_ports(node):
                for conn in self.conexoes_porta(port):
                    src_node = self.port_node(conn)
                    if src_node is None:
                        continue
                    edges.append((src_node, node))

        dag = nx.DiGraph()
        dag.add_nodes_from(nodes)
        dag.add_edges_from(edges)
        return dag, edges

    def niveis_execucao_paralela(self, dag: nx.DiGraph) -> list[list[object]]:
        """Calcula niveis de execucao onde nos do mesmo nivel podem rodar em paralelo."""
        indegree = {node: dag.in_degree(node) for node in dag.nodes}
        prontos = [node for node, grau in indegree.items() if grau == 0]
        niveis: list[list[object]] = []
        while prontos:
            nivel = list(prontos)
            niveis.append(nivel)
            proximos: list[object] = []
            for node in nivel:
                for succ in dag.successors(node):
                    indegree[succ] -= 1
                    if indegree[succ] == 0:
                        proximos.append(succ)
            prontos = proximos
        return niveis

    def componentes_independentes(self, dag: nx.DiGraph) -> list[list[object]]:
        """Agrupa nos por componentes desconectados."""
        componentes: list[list[object]] = []
        for comp in nx.weakly_connected_components(dag):
            componentes.append(list(comp))
        return componentes

    def atualizar_pipeline_viewer(self) -> None:
        """Atualiza o painel textual de visualizacao do DAG."""
        w = self._window
        if not hasattr(w, "_dag_view"):
            return

        nodes = self.coletar_nos_conectados()
        if not nodes:
            w._dag_view.setPlainText(w._tr("dag_empty"))
            return

        dag, edges = self.build_dag(nodes)
        try:
            ordem = list(nx.topological_sort(dag))
            ordem_txt = " -> ".join(w._node_presentation_service.nome_exibicao_no(n) for n in ordem)
        except nx.NetworkXUnfeasible:
            ordem_txt = w._tr("dag_cycle")

        linhas = [w._tr("dag_order"), ordem_txt]
        if nx.is_directed_acyclic_graph(dag):
            niveis = self.niveis_execucao_paralela(dag)
            componentes = self.componentes_independentes(dag)
            linhas.append("")
            linhas.append(w._tr("dag_components", count=len(componentes)))
            linhas.append(
                w._tr(
                    "dag_parallel_by_component",
                    value=w._tr("yes_word") if len(componentes) > 1 else w._tr("no_word"),
                )
            )
            linhas.append("")
            linhas.append(w._tr("dag_parallel_levels"))
            for idx, nivel in enumerate(niveis, start=1):
                linhas.append(
                    f"- {w._tr('dag_stage', index=idx)}: "
                    + ", ".join(w._node_presentation_service.nome_exibicao_no(n) for n in nivel)
                )
        linhas.extend(["", w._tr("dag_edges")])
        if edges:
            for src, dst in edges:
                linhas.append(
                    f"- {w._node_presentation_service.nome_exibicao_no(src)} -> {w._node_presentation_service.nome_exibicao_no(dst)}"
                )
        else:
            linhas.append(w._tr("dag_no_connections"))

        w._dag_view.setPlainText("\n".join(linhas))
