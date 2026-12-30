"""
Autor: George Silva Alves
Data: 22/03/2026
Descricao: Centraliza o registro e os metadados dos blocos manuais do BGR.
"""

from __future__ import annotations

import unicodedata

from statblocks.blocks.data.filter import FilterNode
from statblocks.blocks.data.load_api import LoadAPINode
from statblocks.blocks.data.load_csv import LoadCSVNode
from statblocks.blocks.data.load_excel import LoadExcelNode
from statblocks.blocks.data.load_google_sheets import LoadGoogleSheetsNode
from statblocks.blocks.data.load_json import LoadJSONNode
from statblocks.blocks.data.load_sql import LoadSQLNode
from statblocks.blocks.data.load_tsv import LoadTSVNode
from statblocks.blocks.data.load_txt import LoadTXTNode
from statblocks.blocks.data.load_xlsx import LoadXLSXNode
from statblocks.blocks.export.export_table_csv import ExportTableCSVNode
from statblocks.blocks.export.export_table_pdf import ExportTablePDFNode
from statblocks.blocks.export.export_table_txt import ExportTableTXTNode
from statblocks.blocks.plots.bar_chart import BarChartNode
from statblocks.blocks.plots.boxplot import BoxPlotNode
from statblocks.blocks.plots.bubble_plot import BubblePlotNode
from statblocks.blocks.plots.density_plot import DensityPlotNode
from statblocks.blocks.plots.heatmap import HeatmapNode
from statblocks.blocks.plots.histogram import HistogramNode
from statblocks.blocks.plots.line_plot import LinePlotNode
from statblocks.blocks.plots.pairs_plot import PairsPlotNode
from statblocks.blocks.plots.pie_chart import PieChartNode
from statblocks.blocks.plots.scatter_plot import ScatterPlotNode
from statblocks.blocks.plots.violin_plot import ViolinPlotNode
from statblocks.blocks.stats.anova import AnovaNode
from statblocks.blocks.stats.chi_square import ChiSquareNode
from statblocks.blocks.stats.correlation import CorrelationNode
from statblocks.blocks.stats.descriptive_stats import DescriptiveStatsNode
from statblocks.blocks.stats.kmeans import KMeansNode
from statblocks.blocks.stats.linear_regression import LinearRegressionNode
from statblocks.blocks.stats.pca import PCANode
from statblocks.blocks.stats.t_test import TTestNode
from statblocks.blocks.stats.time_series import TimeSeriesNode
from statblocks.blocks.transform.arrange import ArrangeNode
from statblocks.blocks.transform.group_by import GroupByNode
from statblocks.blocks.transform.join import JoinNode
from statblocks.blocks.transform.mutate import MutateNode
from statblocks.blocks.transform.pivot_longer import PivotLongerNode
from statblocks.blocks.transform.pivot_wider import PivotWiderNode
from statblocks.blocks.transform.remove_na import RemoveNANode
from statblocks.blocks.transform.select_columns import SelectColumnsNode


def _node_type_name(node_cls) -> str:
    return f"{getattr(node_cls, '__identifier__', 'statblocks')}.{node_cls.__name__}"


def _meta(
    node_cls,
    *,
    roles: tuple[str, ...] = (),
    groups: tuple[str, ...] = (),
    combo_fields: dict[str, str] | None = None,
    profile_cache_props: tuple[str, ...] = (),
    list_props: tuple[str, ...] = (),
    single_props: tuple[str, ...] = (),
    formula_props: tuple[str, ...] = (),
) -> tuple[str, dict[str, object]]:
    return (
        _node_type_name(node_cls),
        {
            "roles": set(roles),
            "groups": set(groups),
            "combo_fields": dict(combo_fields or {}),
            "profile_cache_props": list(profile_cache_props),
            "validation_rules": {
                "list_props": list(list_props),
                "single_props": list(single_props),
                "formula_props": list(formula_props),
            },
        },
    )


BUILTIN_NODE_CLASSES = (
    LoadCSVNode,
    LoadExcelNode,
    LoadTXTNode,
    LoadTSVNode,
    LoadXLSXNode,
    LoadJSONNode,
    LoadSQLNode,
    LoadGoogleSheetsNode,
    LoadAPINode,
    FilterNode,
    SelectColumnsNode,
    RemoveNANode,
    GroupByNode,
    MutateNode,
    ArrangeNode,
    JoinNode,
    PivotLongerNode,
    PivotWiderNode,
    ScatterPlotNode,
    HistogramNode,
    BoxPlotNode,
    BarChartNode,
    LinePlotNode,
    HeatmapNode,
    PieChartNode,
    BubblePlotNode,
    PairsPlotNode,
    ViolinPlotNode,
    DensityPlotNode,
    DescriptiveStatsNode,
    LinearRegressionNode,
    CorrelationNode,
    TTestNode,
    AnovaNode,
    PCANode,
    ChiSquareNode,
    KMeansNode,
    TimeSeriesNode,
    ExportTableCSVNode,
    ExportTableTXTNode,
    ExportTablePDFNode,
)

BUILTIN_NODE_METADATA = dict(
    [
        _meta(LoadCSVNode, roles=("table", "input")),
        _meta(LoadExcelNode, roles=("table", "input")),
        _meta(LoadTXTNode, roles=("table", "input"), groups=("input_txt",), profile_cache_props=("sep",)),
        _meta(LoadTSVNode, roles=("table", "input")),
        _meta(LoadXLSXNode, roles=("table", "input"), groups=("input_xlsx",), profile_cache_props=("sheet",)),
        _meta(LoadJSONNode, roles=("table", "input"), groups=("input_json",), profile_cache_props=("flatten",)),
        _meta(
            LoadSQLNode,
            roles=("table", "input"),
            groups=("input_sql",),
            profile_cache_props=("connection", "query"),
        ),
        _meta(
            LoadGoogleSheetsNode,
            roles=("table", "input"),
            groups=("input_google_sheets",),
            profile_cache_props=("sheet_url", "sheet_name"),
        ),
        _meta(LoadAPINode, roles=("table", "input"), groups=("input_api",), profile_cache_props=("url",)),
        _meta(FilterNode, roles=("table", "transform")),
        _meta(
            SelectColumnsNode,
            roles=("table", "transform"),
            groups=("select_columns",),
            list_props=("columns",),
        ),
        _meta(RemoveNANode, roles=("table", "transform"), list_props=("columns",)),
        _meta(GroupByNode, roles=("table", "transform"), list_props=("columns",)),
        _meta(MutateNode, roles=("table", "transform")),
        _meta(ArrangeNode, roles=("table", "transform"), list_props=("columns",)),
        _meta(JoinNode, roles=("table", "transform"), list_props=("by",)),
        _meta(PivotLongerNode, roles=("table", "transform"), list_props=("columns",)),
        _meta(
            PivotWiderNode,
            roles=("table", "transform"),
            list_props=("names_from", "values_from"),
        ),
        _meta(
            ScatterPlotNode,
            roles=("plot",),
            groups=("xy_numeric_fields",),
            combo_fields={"x": "numeric", "y": "numeric"},
        ),
        _meta(
            HistogramNode,
            roles=("plot",),
            groups=("single_numeric_column",),
            combo_fields={"column": "numeric"},
        ),
        _meta(
            BoxPlotNode,
            roles=("plot",),
            groups=("categorical_numeric_xy",),
            combo_fields={"x": "categorical", "y": "numeric"},
        ),
        _meta(
            BarChartNode,
            roles=("plot",),
            groups=("categorical_numeric_xy",),
            combo_fields={"x": "categorical", "y": "numeric"},
        ),
        _meta(
            LinePlotNode,
            roles=("plot",),
            groups=("xy_numeric_fields",),
            combo_fields={"x": "numeric", "y": "numeric"},
        ),
        _meta(
            HeatmapNode,
            roles=("plot",),
            groups=("multi_numeric_columns",),
            combo_fields={"columns": "numeric_multi"},
        ),
        _meta(
            PieChartNode,
            roles=("plot",),
            groups=("pie_fields",),
            combo_fields={"labels": "categorical", "values": "numeric"},
        ),
        _meta(
            BubblePlotNode,
            roles=("plot",),
            groups=("bubble_fields",),
            combo_fields={"x": "numeric", "y": "numeric", "size": "numeric"},
        ),
        _meta(
            PairsPlotNode,
            roles=("plot",),
            groups=("multi_numeric_columns",),
            combo_fields={"columns": "numeric_multi"},
        ),
        _meta(
            ViolinPlotNode,
            roles=("plot",),
            groups=("categorical_numeric_xy",),
            combo_fields={"x": "categorical", "y": "numeric"},
        ),
        _meta(
            DensityPlotNode,
            roles=("plot",),
            groups=("density_fields",),
            combo_fields={"x": "numeric", "group": "categorical"},
        ),
        _meta(
            DescriptiveStatsNode,
            roles=("stats",),
            groups=("single_numeric_column",),
            combo_fields={"column": "numeric"},
        ),
        _meta(
            LinearRegressionNode,
            roles=("stats",),
            groups=("xy_numeric_fields",),
            combo_fields={"x": "numeric", "y": "numeric"},
        ),
        _meta(CorrelationNode, roles=("stats",)),
        _meta(TTestNode, roles=("stats",), formula_props=("formula",)),
        _meta(AnovaNode, roles=("stats",), formula_props=("formula",)),
        _meta(PCANode, roles=("stats",)),
        _meta(
            ChiSquareNode,
            roles=("stats",),
            groups=("categorical_pair_fields",),
            combo_fields={"x": "categorical", "y": "categorical"},
        ),
        _meta(
            KMeansNode,
            roles=("stats",),
            groups=("multi_numeric_columns",),
            combo_fields={"columns": "numeric_multi"},
            list_props=("columns",),
        ),
        _meta(
            TimeSeriesNode,
            roles=("stats",),
            groups=("single_numeric_column",),
            combo_fields={"column": "numeric"},
            single_props=("column",),
        ),
        _meta(ExportTableCSVNode, roles=("export",)),
        _meta(ExportTableTXTNode, roles=("export",)),
        _meta(ExportTablePDFNode, roles=("export",)),
    ]
)


class NodeRegistryService:
    """Registra blocos e expõe metadados unificados dos tipos visuais do BGR."""

    def __init__(self, window) -> None:
        self._window = window

    def registrar_blocos_manuais(self) -> None:
        """Registra os blocos embutidos no NodeGraphQt."""
        for node_cls in BUILTIN_NODE_CLASSES:
            self._window.graph.register_node(node_cls)

    def tipo_no(self, node: object) -> str:
        """Retorna o identificador do nó de forma segura."""
        node_type = getattr(node, "type_", None)
        if callable(node_type):
            try:
                return str(node_type() or "")
            except Exception:
                return ""
        return str(node_type or "")

    def nome_no(self, node: object) -> str:
        """Retorna o nome exibível do nó sem assumir que `name` é chamável."""
        try:
            nome_attr = getattr(node, "name", None)
            nome = nome_attr() if callable(nome_attr) else nome_attr
        except Exception:
            nome = ""
        if nome:
            return str(nome)
        nome_const = getattr(node, "NODE_NAME", "")
        if nome_const:
            return str(nome_const)
        return node.__class__.__name__

    def normalizar_categoria(self, titulo: str) -> str:
        """Normaliza textos de categoria para chaves internas estáveis."""
        try:
            titulo = unicodedata.normalize("NFKD", titulo)
            titulo = "".join(c for c in titulo if ord(c) < 128)
        except Exception:
            pass
        return str(titulo or "").replace(" ", "_").lower()

    def metadados_tipo(self, node_type: str, auto_node_info: dict[str, dict[str, object]] | None = None) -> dict[str, object]:
        """Retorna os metadados de um tipo de nó, incluindo auto-blocos quando existirem."""
        base = BUILTIN_NODE_METADATA.get(node_type, {})
        roles = set(base.get("roles", set()))
        groups = set(base.get("groups", set()))
        combo_fields = dict(base.get("combo_fields", {}))
        validation_rules = {
            "list_props": list((base.get("validation_rules") or {}).get("list_props", [])),
            "single_props": list((base.get("validation_rules") or {}).get("single_props", [])),
            "formula_props": list((base.get("validation_rules") or {}).get("formula_props", [])),
        }
        profile_cache_props = list(base.get("profile_cache_props", []))
        category = ""

        info = dict((auto_node_info or {}).get(node_type, {}) or {})
        if info:
            category = self.normalizar_categoria(str(info.get("category", "")))
            if category in {"graficos", "plots"} or "graf" in category:
                roles.add("plot")
            if category in {"estatistica", "stats"} or "estat" in category or "probab" in category:
                roles.add("stats")
            if category in {"transformacoes", "entradas", "dados", "data"} or "transform" in category or "entrada" in category:
                roles.add("table")
        return {
            "type": node_type,
            "category": category,
            "roles": roles,
            "groups": groups,
            "combo_fields": combo_fields,
            "validation_rules": validation_rules,
            "profile_cache_props": profile_cache_props,
        }

    def metadados_no(self, node: object, auto_node_info: dict[str, dict[str, object]] | None = None) -> dict[str, object]:
        """Retorna metadados consolidados de um nó concreto."""
        meta = self.metadados_tipo(self.tipo_no(node), auto_node_info=auto_node_info)
        roles = set(meta["roles"])
        if getattr(node, "IS_TABLE_INPUT", False):
            roles.update({"table", "input"})
        if getattr(node, "IS_PLOT_NODE", False):
            roles.add("plot")
        meta["roles"] = roles
        return meta

    def tem_papel(self, node: object, role: str, auto_node_info: dict[str, dict[str, object]] | None = None) -> bool:
        """Indica se o nó exerce um papel lógico, como plot, stats ou table."""
        return role in self.metadados_no(node, auto_node_info=auto_node_info).get("roles", set())

    def esta_em_grupo(
        self,
        node: object,
        *group_names: str,
        auto_node_info: dict[str, dict[str, object]] | None = None,
    ) -> bool:
        """Indica se o nó pertence a algum grupo semântico de interface."""
        groups = self.metadados_no(node, auto_node_info=auto_node_info).get("groups", set())
        return any(group_name in groups for group_name in group_names)

    def campos_combo(self, node: object, auto_node_info: dict[str, dict[str, object]] | None = None) -> dict[str, str]:
        """Retorna o perfil de campos contextuais do nó."""
        return dict(self.metadados_no(node, auto_node_info=auto_node_info).get("combo_fields", {}))

    def regras_validacao(self, node: object, auto_node_info: dict[str, dict[str, object]] | None = None) -> dict[str, list[str]]:
        """Retorna regras de validação genérica para colunas e fórmulas."""
        meta = self.metadados_no(node, auto_node_info=auto_node_info)
        regras = meta.get("validation_rules", {})
        return {
            "list_props": list(regras.get("list_props", [])),
            "single_props": list(regras.get("single_props", [])),
            "formula_props": list(regras.get("formula_props", [])),
        }

    def props_cache_perfil(self, node: object, auto_node_info: dict[str, dict[str, object]] | None = None) -> list[str]:
        """Retorna propriedades que alteram o cache de preview de entradas."""
        return list(self.metadados_no(node, auto_node_info=auto_node_info).get("profile_cache_props", []))
