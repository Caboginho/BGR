"""
Autor: George Silva Alves
Data: 14/03/2026
Descricao: Gerenciador de pipeline com DAG usando NetworkX.
"""

from __future__ import annotations

# Importa dataclass para representar arestas com clareza.
from dataclasses import dataclass
# Importa o Path para manipular caminhos de arquivos.
from pathlib import Path
# Importa tipos utilitarios para anotar colecoes.
from typing import Iterable

# Importa o NetworkX para construir e percorrer o DAG.
import networkx as nx
from NodeGraphQt.errors import NodeRegistrationError

# Importa o executor de scripts R para salvar e rodar o pipeline.
from statblocks.execution.r_runner import executar_script_r, salvar_script_r
from statblocks.i18n import translate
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


class PipelineManager:
    """Gerencia a geracao do script R a partir do grafo."""

    def __init__(self, graph) -> None:
        # Guarda a referencia do grafo visual.
        self._graph = graph
        self._language = "pt-BR"

    def set_language(self, language: str) -> None:
        """Define o idioma usado nos comentarios do script."""
        self._language = language if language in {"pt-BR", "en-US"} else "pt-BR"

    def gerar_script(
        self,
        nodes: list[object] | None = None,
        plot_device: str = "pdf",
    ) -> tuple[str, list[str]]:
        """Gera o script R a partir dos nos informados."""
        # Se nao foram informados nos, usa todos do grafo.
        if nodes is None:
            nodes = list(self._graph.all_nodes())

        # Coleta as conexoes entre os nos.
        edges = _coletar_arestas(nodes)

        # Constroi o DAG via NetworkX.
        dag = _construir_dag(nodes, edges)

        # Detecta ciclos e ordena topologicamente.
        try:
            ordem = list(nx.topological_sort(dag))
        except nx.NetworkXUnfeasible:
            return "", ["Ciclo detectado no pipeline. Remova conexoes circulares."]

        # Define nomes de saida para cada porta.
        output_vars = _atribuir_variaveis_saida(ordem, language=self._language)

        # Gera o codigo de cada no em ordem topologica.
        linhas: list[str] = []
        erros: list[str] = []
        plot_detectado = False

        for idx, node in enumerate(ordem, start=1):
            # Resolve entradas com base nas conexoes.
            inputs = _resolver_entradas(node, edges, output_vars)
            outputs = output_vars.get(node, {})

            # Chama o metodo padrao de geracao de codigo.
            try:
                codigo = node.generate_r_code(inputs, outputs)
            except AttributeError:
                # Trata nos que nao implementam a interface esperada.
                erros.append("Bloco sem metodo generate_r_code.")
                continue
            except ValueError as exc:
                erros.append(str(exc))
                continue

            # Acumula linhas validas.
            if codigo:
                if getattr(node, "IS_PLOT_NODE", False) or _parece_plot(node):
                    plot_detectado = True
                linhas.append(_comentario_etapa(node, idx, outputs, self._language))
                linhas.append(codigo.strip())

        # Se houve erros, retorna tudo vazio para evitar script parcial.
        if erros:
            return "", erros

        # Se houve grafico, encapsula com dispositivo definido.
        if plot_detectado:
            # Define extensao conforme o dispositivo.
            device = (plot_device or "pdf").lower()
            ext = "pdf" if device == "pdf" else "png"
            output_path = f"output/output.{ext}"
            if device == "pdf":
                header = _pdf_device(output_path)
            else:
                header = _png_device(output_path)
            footer = "invisible(grDevices::dev.off())"
            linhas = [header] + linhas + [footer]

        # Retorna o script completo.
        return "\n\n".join(linhas), []

    def gerar_script_reprodutivel(
        self,
        nodes: list[object] | None = None,
    ) -> tuple[str, list[str]]:
        """
        Gera um script R comentado, pronto para artigo e reproducao.

        A estrategia eh:
        - gerar o script base
        - inserir um cabecalho descritivo
        - comentar cada bloco com um numero de passo
        """
        # Usa PDF como padrao para reproducao de graficos.
        script, erros = self.gerar_script(nodes, plot_device="pdf")
        if erros:
            return "", erros

        # Monta cabecalho em portugues.
        header = [
            "# ------------------------------------------------------------",
            f"# {translate(self._language, 'r_script_title')}",
            f"# {translate(self._language, 'r_script_author')}: George Silva Alves",
            f"# {translate(self._language, 'r_script_generated')}",
            f"# {translate(self._language, 'r_script_order')}",
            "# ------------------------------------------------------------",
            "",
        ]

        # Separa em blocos por linhas em branco.
        linhas = script.splitlines()
        blocos: list[list[str]] = []
        atual: list[str] = []
        for linha in linhas:
            if linha.strip() == "":
                if atual:
                    blocos.append(atual)
                    atual = []
                continue
            atual.append(linha)
        if atual:
            blocos.append(atual)

        # Comenta cada bloco com um passo.
        out_lines: list[str] = []
        out_lines.extend(header)
        for idx, bloco in enumerate(blocos, start=1):
            out_lines.append(
                f"# {translate(self._language, 'r_step')} {idx:02d}: {_nome_legivel_no(bloco[0])}"
            )
            out_lines.extend(bloco)
            out_lines.append("")

        return "\n".join(out_lines).rstrip() + "\n", []

    def salvar_script(self, path: Path, script: str) -> None:
        """Salva o script R no caminho informado."""
        salvar_script_r(script, path)

    def executar_script(self, path: Path) -> None:
        """Executa o script R no caminho informado."""
        executar_script_r(path)


def _png_device(path: str) -> str:
    """Retorna comando R para PNG em alta resolucao."""
    return (
        f'png("{path}", width=2400, height=1600, '
        'res=220, bg="white")'
    )


def _pdf_device(path: str) -> str:
    """Retorna comando R para PDF com dimensoes maiores."""
    return f'pdf("{path}", width=14, height=9, paper="special")'


def _construir_dag(nodes: Iterable[object], edges: list[Edge]) -> nx.DiGraph:
    """Constroi um DAG do NetworkX a partir dos nos e arestas."""
    dag = nx.DiGraph()
    # Adiciona todos os nos ao grafo.
    dag.add_nodes_from(nodes)
    # Adiciona arestas direcionadas.
    for edge in edges:
        dag.add_edge(edge.source, edge.target)
    return dag


def _coletar_arestas(nodes: Iterable[object]) -> list[Edge]:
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


def _atribuir_variaveis_saida(
    nodes: Iterable[object],
    language: str = "pt-BR",
) -> dict[object, dict[str, str]]:
    """Cria nomes unicos de variaveis R para cada saida."""
    output_vars: dict[object, dict[str, str]] = {}
    for idx, node in enumerate(nodes, start=1):
        node_vars: dict[str, str] = {}
        no_slug = _safe_name(_nome_no(node))
        for port in iter_output_ports(node):
            porta = port_name(port)
            if not porta:
                continue
            prefixo = "etapa" if language == "pt-BR" else "step"
            porta_slug = _safe_name(_nome_porta_legivel(porta, language))
            node_vars[porta] = f"{prefixo}_{idx:02d}_{no_slug}_{porta_slug}"
        output_vars[node] = node_vars
    return output_vars


def _resolver_entradas(
    node: object,
    edges: list[Edge],
    output_vars: dict[object, dict[str, str]],
) -> dict[str, str]:
    """Mapeia entradas do no para as variaveis de saida."""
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


def _nome_no(node: object) -> str:
    """Retorna nome legivel e estavel do no para comentarios/variaveis."""
    nome = ""
    try:
        if hasattr(node, "name"):
            nome_attr = node.name
            nome = nome_attr() if callable(nome_attr) else str(nome_attr)
    except Exception:
        nome = ""
    if not nome:
        nome = getattr(node, "NODE_NAME", "") or node.__class__.__name__
    return str(nome)


def _nome_porta_legivel(port_name: str, language: str) -> str:
    """Traduz nomes padrao de portas para algo mais humano no script."""
    mapa = {
        "pt-BR": {
            "data": "dados",
            "plot": "grafico",
            "result": "resultado",
            "model": "modelo",
            "left": "entrada_esquerda",
            "right": "entrada_direita",
        },
        "en-US": {
            "data": "data",
            "plot": "plot",
            "result": "result",
            "model": "model",
            "left": "left_input",
            "right": "right_input",
        },
    }
    return mapa.get(language, mapa["pt-BR"]).get(port_name, port_name)


def _comentario_etapa(
    node: object,
    step_index: int,
    outputs: dict[str, str],
    language: str,
) -> str:
    """Monta comentario explicativo para cada etapa do script R."""
    nome_no = _nome_no(node)
    saidas = ", ".join(_nome_porta_legivel(porta, language) for porta in outputs) or (
        "resultado" if language == "pt-BR" else "result"
    )
    return (
        f"# {translate(language, 'r_step')} {step_index:02d}: {nome_no}\n"
        f"# {translate(language, 'r_purpose')}: {translate(language, 'r_step_output')} \"{saidas}\"."
    )


def _nome_legivel_no(first_line: str) -> str:
    """Extrai um nome simples a partir da primeira linha comentada ou de codigo."""
    linha = (first_line or "").strip()
    if linha.startswith("#"):
        return linha.lstrip("#").strip()
    return linha[:80]




def _parece_plot(node: object) -> bool:
    """Heuristica simples para identificar blocos de plot mesmo sem flag."""
    nome = getattr(node, "NODE_NAME", "") or ""
    txt = nome.lower()
    for chave in ["plot", "hist", "box", "bar", "heat", "gg", "violin", "density"]:
        if chave in txt:
            return True
    return False
