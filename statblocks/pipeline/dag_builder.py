"""
Autor: George Silva Alves
Data: 14/03/2026
Descricao: Utilitarios para montar e ordenar o DAG do pipeline.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable

from statblocks.services.nodegraph_port_service import (
    connected_ports,
    iter_input_ports,
    iter_output_ports,
    port_name,
    port_node,
)


@dataclass(frozen=True)
class Edge:
    """Representa uma conexao entre nos no pipeline."""

    source: object
    target: object
    source_port: str
    target_port: str


def coletar_arestas(nodes: Iterable[object]) -> list[Edge]:
    """Coleta todas as conexoes entre portas de entrada e saida."""
    edges: list[Edge] = []
    for node in nodes:
        for port in iter_input_ports(node):
            target_port = port_name(port)
            for conn in connected_ports(port):
                source_node = port_node(conn)
                if source_node is None:
                    continue
                source_port = port_name(conn)
                edges.append(Edge(source_node, node, source_port, target_port))
    return edges


def ordenar_topologicamente(
    nodes: list[object],
    edges: list[Edge],
) -> tuple[list[object], list[str]]:
    """Ordena os nos respeitando dependencias do DAG."""
    in_degree = {node: 0 for node in nodes}
    outgoing: dict[object, list[object]] = {node: [] for node in nodes}

    for edge in edges:
        outgoing[edge.source].append(edge.target)
        in_degree[edge.target] += 1

    queue = [node for node in nodes if in_degree[node] == 0]
    order: list[object] = []

    while queue:
        node = queue.pop(0)
        order.append(node)
        for neighbor in outgoing[node]:
            in_degree[neighbor] -= 1
            if in_degree[neighbor] == 0:
                queue.append(neighbor)

    if len(order) != len(nodes):
        return [], ["Ciclo detectado no pipeline. Remova conexoes circulares."]
    return order, []


def atribuir_variaveis_saida(nodes: list[object]) -> dict[object, dict[str, str]]:
    """Cria nomes unicos de variaveis R para cada saida de no."""
    output_vars: dict[object, dict[str, str]] = {}
    for idx, node in enumerate(nodes, start=1):
        node_vars: dict[str, str] = {}
        for port in iter_output_ports(node):
            porta = port_name(port)
            if not porta:
                continue
            node_vars[porta] = f"n{idx}_{_safe_name(porta)}"
        output_vars[node] = node_vars
    return output_vars


def resolver_entradas(
    node: object,
    edges: list[Edge],
    output_vars: dict[object, dict[str, str]],
) -> dict[str, str]:
    """Mapeia as entradas do no para variaveis de saida."""
    inputs: dict[str, str] = {}
    for edge in edges:
        if edge.target is node:
            source_var = output_vars.get(edge.source, {}).get(edge.source_port)
            if source_var:
                inputs[edge.target_port] = source_var
    return inputs


def _safe_name(value: str) -> str:
    """Normaliza nomes para uso seguro em variaveis R."""
    return "".join(ch if ch.isalnum() else "_" for ch in value).lower()

