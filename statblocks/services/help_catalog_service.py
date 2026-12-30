"""
Autor: George Silva Alves
Data: 24/03/2026
Descricao: Catalogo de entradas/saidas e descricoes didaticas dos blocos do BGR.
"""

from __future__ import annotations


class HelpCatalogService:
    """Centraliza descricoes de entradas e saidas dos blocos."""

    def __init__(self, window) -> None:
        self._window = window

    def io_descricao(self, node_type: str, node: object | None) -> tuple[list[str], list[str]]:
        """Retorna descricao de entradas e saidas para o bloco."""
        io_map = {
            "statblocks.LoadCSVNode": (
                [
                    "file_path: nome do arquivo em data/ ou dados_usuario/data/ (ex: botany_iris.csv)",
                    "file_path: caminho completo opcional (ex: C:/Bases/minha_tabela.csv)",
                ],
                ["data: tabela carregada"],
            ),
            "statblocks.LoadTXTNode": (
                [
                    "file_path: nome do arquivo em data/ ou dados_usuario/data/",
                    "file_path: caminho completo opcional",
                    "sep: separador",
                    "header: TRUE/FALSE",
                ],
                ["data: tabela carregada"],
            ),
            "statblocks.LoadTSVNode": (
                [
                    "file_path: nome do arquivo em data/ ou dados_usuario/data/",
                    "file_path: caminho completo opcional",
                ],
                ["data: tabela carregada"],
            ),
            "statblocks.LoadXLSXNode": (
                [
                    "file_path: nome do arquivo em data/ ou dados_usuario/data/",
                    "file_path: caminho completo opcional",
                    "sheet: nome da aba ou indice humano (1 = primeira aba)",
                ],
                ["data: tabela carregada"],
            ),
            "statblocks.LoadExcelNode": (
                [
                    "file_path: nome do arquivo em data/ ou dados_usuario/data/",
                    "file_path: caminho completo opcional",
                    "sheet: nome da aba ou indice humano (1 = primeira aba)",
                ],
                ["data: tabela carregada"],
            ),
            "statblocks.LoadJSONNode": (
                [
                    "file_path: nome do arquivo em data/ ou dados_usuario/data/",
                    "file_path: caminho completo opcional",
                    "flatten: TRUE/FALSE",
                ],
                ["data: tabela carregada"],
            ),
            "statblocks.LoadSQLNode": (
                [
                    "driver: ex RSQLite::SQLite()",
                    "connection: ex dbname=\"dados_usuario/data/minha_base.db\"",
                    "query: SQL",
                ],
                ["data: tabela carregada"],
            ),
            "statblocks.FilterNode": (
                ["data: tabela", "condition: ex coluna_a > 100"],
                ["data: tabela filtrada"],
            ),
            "statblocks.SelectColumnsNode": (
                ["data: tabela", "columns: ex coluna_a,categoria"],
                ["data: tabela com colunas selecionadas"],
            ),
            "statblocks.RemoveNANode": (
                ["data: tabela", "columns (opcional): ex coluna_a,coluna_b"],
                ["data: tabela sem NA"],
            ),
            "statblocks.GroupByNode": (
                ["data: tabela", "columns: ex categoria"],
                ["data: tabela agrupada"],
            ),
            "statblocks.MutateNode": (
                ["data: tabela", "expression: ex nova_coluna = coluna_a*2"],
                ["data: tabela com novas colunas"],
            ),
            "statblocks.ArrangeNode": (
                ["data: tabela", "columns: ex desc(coluna_a)"],
                ["data: tabela ordenada"],
            ),
            "statblocks.JoinNode": (
                ["left: tabela 1", "right: tabela 2", "by: colunas de chave"],
                ["data: tabela combinada"],
            ),
            "statblocks.PivotLongerNode": (
                ["data: tabela", "columns: colunas a pivotar"],
                ["data: tabela em formato longo"],
            ),
            "statblocks.PivotWiderNode": (
                ["data: tabela", "names_from: coluna", "values_from: coluna"],
                ["data: tabela em formato largo"],
            ),
            "statblocks.ScatterPlotNode": (
                ["data: tabela", "x: coluna numerica", "y: coluna numerica"],
                ["plot: grafico de dispersao"],
            ),
            "statblocks.HistogramNode": (
                ["data: tabela", "column: coluna numerica"],
                ["plot: histograma"],
            ),
            "statblocks.BoxPlotNode": (
                ["data: tabela", "x: categoria", "y: numerico"],
                ["plot: boxplot por grupo"],
            ),
            "statblocks.BarChartNode": (
                ["data: tabela", "x: categoria", "y (opcional): numerico"],
                ["plot: grafico de barras"],
            ),
            "statblocks.LinePlotNode": (
                ["data: tabela", "x: coluna", "y: coluna numerica"],
                ["plot: grafico de linha"],
            ),
            "statblocks.HeatmapNode": (
                ["data: tabela", "columns (opcional): numericas"],
                ["plot: mapa de calor"],
            ),
            "statblocks.DescriptiveStatsNode": (
                ["data: tabela", "column (opcional)"],
                ["result: resumo estatistico"],
            ),
            "statblocks.LinearRegressionNode": (
                ["data: tabela", "x: coluna numerica", "y: coluna numerica"],
                ["result: modelo lm"],
            ),
            "statblocks.CorrelationNode": (
                ["data: tabela", "columns (opcional)"],
                ["result: matriz de correlacao"],
            ),
            "statblocks.TTestNode": (
                ["data: tabela", "formula: ex coluna_a ~ categoria"],
                ["result: teste t"],
            ),
            "statblocks.AnovaNode": (
                ["data: tabela", "formula: ex coluna_a ~ categoria"],
                ["result: ANOVA"],
            ),
            "statblocks.PCANode": (
                ["data: tabela", "columns (opcional)"],
                ["result: PCA (prcomp)"],
            ),
            "statblocks.ExportTableCSVNode": (
                ["data: tabela", "file_path: caminho de saida"],
                ["arquivo CSV gerado"],
            ),
            "statblocks.ExportTableTXTNode": (
                ["data: tabela", "file_path: caminho de saida"],
                ["arquivo TXT gerado"],
            ),
            "statblocks.ExportTablePDFNode": (
                ["data: tabela", "file_path: caminho de saida"],
                ["arquivo PDF gerado"],
            ),
        }
        if node_type in io_map:
            return io_map[node_type]

        entradas = ["data (opcional): tabela de entrada"]
        saidas = ["result: saida da funcao R"]
        if node is not None:
            try:
                topo = self._window._pipeline_topology_service
                entradas = [topo.port_name(p) for p in topo.iter_input_ports(node)]
                saidas = [topo.port_name(p) for p in topo.iter_output_ports(node)]
            except Exception:
                pass
        return entradas, saidas
