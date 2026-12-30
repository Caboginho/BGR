"""
Autor: George Silva Alves
Data: 14/03/2026
Descricao: Gera o script R a partir do grafo visual.
"""

from __future__ import annotations

from statblocks.pipeline.dag_builder import (
    atribuir_variaveis_saida,
    coletar_arestas,
    ordenar_topologicamente,
    resolver_entradas,
)


def gerar_script_r(graph) -> tuple[str, list[str]]:
    """Gera o script R e retorna lista de erros."""
    nodes = list(graph.all_nodes())
    edges = coletar_arestas(nodes)
    ordem, erros = ordenar_topologicamente(nodes, edges)
    if erros:
        return "", erros

    output_vars = atribuir_variaveis_saida(ordem)
    linhas: list[str] = []
    plot_detectado = False

    for node in ordem:
        inputs = resolver_entradas(node, edges, output_vars)
        outputs = output_vars.get(node, {})
        codigo, erros_node = _chamar_generate_r(node, inputs, outputs)
        if erros_node:
            erros.extend(erros_node)
            continue
        if codigo:
            if getattr(node, "IS_PLOT_NODE", False):
                plot_detectado = True
            linhas.append(codigo)

    if erros:
        return "", erros

    if plot_detectado:
        header = 'png("output/plot.png")'
        footer = "invisible(grDevices::dev.off())"
        linhas = [header] + linhas + [footer]

    return "\n\n".join(linhas), []


def _chamar_generate_r(
    node: object,
    inputs: dict[str, str],
    outputs: dict[str, str],
) -> tuple[str, list[str]]:
    """Chama a geracao de codigo R do no, capturando erros."""
    if not hasattr(node, "generate_r"):
        return "", []

    try:
        code = node.generate_r(inputs, outputs)
        return code.strip(), []
    except ValueError as exc:
        return "", [str(exc)]
