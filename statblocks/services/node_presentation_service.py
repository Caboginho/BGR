"""
Autor: George Silva Alves
Data: 24/03/2026
Descricao: Servico de apresentacao de nos, nomes traduzidos e categorias auto-geradas.
"""

from __future__ import annotations


class NodePresentationService:
    """Centraliza nomes exibidos e rotulos traduzidos dos blocos."""

    def __init__(self, window) -> None:
        self._window = window

    def mapa_nomes_blocos(self) -> dict[str, str]:
        """Retorna o mapa de traducoes dos blocos manuais por tipo."""
        w = self._window
        return {
            "statblocks.LoadCSVNode": w._tr("block_load_csv"),
            "statblocks.LoadExcelNode": w._tr("block_load_excel"),
            "statblocks.LoadTXTNode": w._tr("block_load_txt"),
            "statblocks.LoadTSVNode": w._tr("block_load_tsv"),
            "statblocks.LoadXLSXNode": w._tr("block_load_xlsx"),
            "statblocks.LoadJSONNode": w._tr("block_load_json"),
            "statblocks.LoadSQLNode": w._tr("block_load_sql"),
            "statblocks.LoadGoogleSheetsNode": w._tr("block_load_google_sheets"),
            "statblocks.LoadAPINode": w._tr("block_load_api_json"),
            "statblocks.FilterNode": w._tr("block_filter"),
            "statblocks.SelectColumnsNode": w._tr("block_select_columns"),
            "statblocks.RemoveNANode": w._tr("block_remove_na"),
            "statblocks.GroupByNode": w._tr("block_group_by"),
            "statblocks.MutateNode": w._tr("block_mutate"),
            "statblocks.ArrangeNode": w._tr("block_arrange"),
            "statblocks.JoinNode": w._tr("block_join"),
            "statblocks.PivotLongerNode": w._tr("block_pivot_longer"),
            "statblocks.PivotWiderNode": w._tr("block_pivot_wider"),
            "statblocks.ScatterPlotNode": w._tr("block_scatter_plot"),
            "statblocks.HistogramNode": w._tr("block_histogram"),
            "statblocks.BoxPlotNode": w._tr("block_box_plot"),
            "statblocks.BarChartNode": w._tr("block_bar_chart"),
            "statblocks.LinePlotNode": w._tr("block_line_plot"),
            "statblocks.HeatmapNode": w._tr("block_heatmap"),
            "statblocks.PieChartNode": w._tr("block_pie_chart"),
            "statblocks.BubblePlotNode": w._tr("block_bubble_plot"),
            "statblocks.PairsPlotNode": w._tr("block_pairs_plot"),
            "statblocks.ViolinPlotNode": w._tr("block_violin_plot"),
            "statblocks.DensityPlotNode": w._tr("block_density_plot"),
            "statblocks.DescriptiveStatsNode": w._tr("block_descriptive_stats"),
            "statblocks.LinearRegressionNode": w._tr("block_linear_regression"),
            "statblocks.CorrelationNode": w._tr("block_correlation"),
            "statblocks.TTestNode": w._tr("block_t_test"),
            "statblocks.AnovaNode": w._tr("block_anova"),
            "statblocks.PCANode": w._tr("block_pca"),
            "statblocks.ChiSquareNode": w._tr("block_chi_square"),
            "statblocks.TimeSeriesNode": w._tr("block_time_series"),
            "statblocks.KMeansNode": w._tr("block_kmeans"),
            "statblocks.ExportTableCSVNode": w._tr("block_export_table_csv"),
            "statblocks.ExportTableTXTNode": w._tr("block_export_table_txt"),
            "statblocks.ExportTablePDFNode": w._tr("block_export_table_pdf"),
        }

    def nome_bloco_traduzido(self, node_type: str | None, fallback: str = "") -> str:
        """Traduz o nome exibido de um bloco manual."""
        if not node_type:
            return fallback
        return self.mapa_nomes_blocos().get(node_type, fallback or node_type)

    def titulo_bloco_auto(self, pacote: str, funcao: str) -> str:
        """Retorna titulo exibivel para blocos auto-gerados."""
        w = self._window
        prefixo = w._tr("auto_block_prefix")
        return f"{prefixo}: {pacote}::{funcao}" if pacote else f"{prefixo}: {funcao}"

    def traduzir_categoria_auto(self, categoria: str) -> str:
        """Traduz categorias vindas do cache dos pacotes R."""
        w = self._window
        valor = (categoria or "").strip().lower()
        mapa = {
            "outros": w._tr("auto_category_other"),
            "graficos": w._tr("auto_category_plots"),
            "gráficos": w._tr("auto_category_plots"),
            "estatistica": w._tr("auto_category_stats"),
            "estatística": w._tr("auto_category_stats"),
            "transformacoes": w._tr("auto_category_transforms"),
            "transformações": w._tr("auto_category_transforms"),
            "exportacao": w._tr("auto_category_export"),
            "exportação": w._tr("auto_category_export"),
            "plots": w._tr("auto_category_plots"),
            "statistics": w._tr("auto_category_stats"),
            "transforms": w._tr("auto_category_transforms"),
            "export": w._tr("auto_category_export"),
            "other": w._tr("auto_category_other"),
        }
        return mapa.get(valor, categoria or w._tr("auto_category_other"))

    def nome_exibicao_no(self, node: object) -> str:
        """Retorna o nome do no conforme o idioma atual."""
        w = self._window
        node_type = w._node_registry_service.tipo_no(node)
        info = w._auto_node_info.get(node_type, {})
        if info.get("func"):
            return self.titulo_bloco_auto(
                str(info.get("package") or ""),
                str(info.get("func") or ""),
            )
        try:
            nome_attr = getattr(node, "name", None)
            atual = nome_attr() if callable(nome_attr) else str(nome_attr or "")
        except Exception:
            atual = ""
        return self.nome_bloco_traduzido(node_type, atual)

    def atualizar_nomes_dos_nos(self) -> None:
        """Atualiza nomes dos blocos manuais ja criados ao trocar idioma."""
        nomes = self.mapa_nomes_blocos()
        for node in self._window.graph.all_nodes():
            node_type = self._window._node_registry_service.tipo_no(node)
            novo = nomes.get(node_type)
            if not novo:
                continue
            try:
                node.set_name(novo)
            except Exception:
                pass
