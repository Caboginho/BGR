"""
Autor: George Silva Alves
Data: 21/03/2026
Descricao: Controlador da biblioteca lateral de blocos e da busca do BGR.
"""

from __future__ import annotations

import re
import unicodedata

from pathlib import Path

from PySide6.QtCore import Qt, QSize, QStringListModel
from PySide6.QtGui import QColor, QFont, QIcon, QPainter, QPixmap
from PySide6.QtWidgets import QListWidgetItem, QMessageBox

from statblocks.blocks.auto_generator.r_block_generator import RBlockGenerator


class BlockLibraryController:
    """Centraliza populacao, busca e interacao da biblioteca lateral de blocos."""

    SEARCH_TEXT_ROLE = Qt.UserRole + 10

    def __init__(self, window) -> None:
        self._window = window

    def carregar_blocos_sidebar(self) -> None:
        """Carrega os blocos na sidebar organizados por tipo."""
        w = self._window
        w._blocks_list.setUpdatesEnabled(False)
        w._blocks_list.blockSignals(True)
        try:
            w._blocks_list.clear()
            w._node_help_map.clear()
            w._auto_node_info.clear()
            self.ensure_category_icons()
            icons_dir = Path("statblocks") / "assets" / "icons"
            icon_map = {
                w._tr("cat_inputs"): icons_dir / "dados.png",
                w._tr("cat_transforms"): icons_dir / "transformacoes.png",
                w._tr("cat_plots"): icons_dir / "plots.png",
                w._tr("cat_stats"): icons_dir / "estatistica.png",
                w._tr("cat_export"): icons_dir / "exportacao.png",
            }
            dicas_man = {
            "statblocks.LoadCSVNode": "Importa dados CSV para o pipeline. Aceita nome em data/ ou em dados_usuario/data/.",
            "statblocks.LoadExcelNode": "Importa planilha Excel (XLSX). Aceita nome em data/ ou em dados_usuario/data/.",
            "statblocks.LoadTXTNode": "Importa TXT com separador configuravel. Aceita nome em data/ ou em dados_usuario/data/.",
            "statblocks.LoadTSVNode": "Importa TSV (tab-separated). Aceita nome em data/ ou em dados_usuario/data/.",
            "statblocks.LoadXLSXNode": "Importa planilhas XLSX (readxl). Aceita nome em data/ ou em dados_usuario/data/.",
            "statblocks.LoadJSONNode": "Importa JSON (jsonlite). Aceita nome em data/ ou em dados_usuario/data/.",
            "statblocks.LoadSQLNode": "Importa dados via SQL (DBI). Pode apontar para bases em dados_usuario/data/.",
            "statblocks.LoadGoogleSheetsNode": "Importa dados do Google Sheets.",
            "statblocks.LoadAPINode": "Importa JSON via API/URL.",
            "statblocks.FilterNode": "Filtra linhas usando condicao R.",
            "statblocks.SelectColumnsNode": "Seleciona colunas especificas.",
            "statblocks.RemoveNANode": "Remove linhas com NA.",
            "statblocks.GroupByNode": "Agrupa dados por colunas.",
            "statblocks.MutateNode": "Cria ou transforma colunas (mutate).",
            "statblocks.ArrangeNode": "Ordena linhas por colunas.",
            "statblocks.JoinNode": "Faz join entre duas tabelas.",
            "statblocks.PivotLongerNode": "Transforma dados para formato longo.",
            "statblocks.PivotWiderNode": "Transforma dados para formato largo.",
            "statblocks.ScatterPlotNode": "Grafico de dispersao (plot).",
            "statblocks.HistogramNode": "Histograma (hist).",
            "statblocks.BoxPlotNode": "Boxplot por grupo.",
            "statblocks.BarChartNode": "Grafico de barras.",
            "statblocks.LinePlotNode": "Grafico de linha.",
            "statblocks.HeatmapNode": "Mapa de calor (heatmap).",
            "statblocks.PieChartNode": "Grafico de pizza por categoria.",
            "statblocks.BubblePlotNode": "Grafico de bolhas (x, y, tamanho).",
            "statblocks.PairsPlotNode": "Grafico de pares (multidimensional).",
            "statblocks.ViolinPlotNode": "Grafico de violino.",
            "statblocks.DensityPlotNode": "Grafico de densidade.",
            "statblocks.DescriptiveStatsNode": "Estatisticas descritivas (summary).",
            "statblocks.LinearRegressionNode": "Regressao linear simples (lm).",
            "statblocks.CorrelationNode": "Matriz de correlacao.",
            "statblocks.TTestNode": "Teste t (t.test).",
            "statblocks.AnovaNode": "ANOVA (aov).",
            "statblocks.PCANode": "PCA (prcomp).",
            "statblocks.ChiSquareNode": "Teste qui-quadrado (chisq.test).",
            "statblocks.KMeansNode": "Clustering K-means.",
            "statblocks.TimeSeriesNode": "Analise basica de serie temporal.",
            "statblocks.ExportTableCSVNode": "Exporta tabela em CSV.",
            "statblocks.ExportTableTXTNode": "Exporta tabela em TXT.",
            "statblocks.ExportTablePDFNode": "Exporta tabela em PDF (gridExtra).",
            }
            categorias = [
            (w._tr("cat_inputs"), [
                (w._tr("block_load_csv"), "statblocks.LoadCSVNode", ["csv", "dados"], "utils", "read.csv"),
                (w._tr("block_load_excel"), "statblocks.LoadExcelNode", ["excel", "xlsx"], "readxl", "read_excel"),
                (w._tr("block_load_txt"), "statblocks.LoadTXTNode", ["txt", "texto"], "utils", "read.table"),
                (w._tr("block_load_tsv"), "statblocks.LoadTSVNode", ["tsv", "tab"], "utils", "read.delim"),
                (w._tr("block_load_xlsx"), "statblocks.LoadXLSXNode", ["xlsx", "excel"], "readxl", "read_excel"),
                (w._tr("block_load_json"), "statblocks.LoadJSONNode", ["json"], "jsonlite", "fromJSON"),
                (w._tr("block_load_sql"), "statblocks.LoadSQLNode", ["sql", "query"], "DBI", "dbGetQuery"),
                (w._tr("block_load_google_sheets"), "statblocks.LoadGoogleSheetsNode", ["sheets", "google"], "googlesheets4", "read_sheet"),
                (w._tr("block_load_api_json"), "statblocks.LoadAPINode", ["api", "json"], "jsonlite", "fromJSON"),
            ]),
            (w._tr("cat_transforms"), [
                (w._tr("block_filter"), "statblocks.FilterNode", ["filter", "filtro"], "base", "subset"),
                (w._tr("block_select_columns"), "statblocks.SelectColumnsNode", ["select", "colunas"], "base", "["),
                (w._tr("block_remove_na"), "statblocks.RemoveNANode", ["remove", "na"], "stats", "na.omit"),
                (w._tr("block_group_by"), "statblocks.GroupByNode", ["group", "agrupar"], "dplyr", "group_by"),
                (w._tr("block_mutate"), "statblocks.MutateNode", ["mutate", "coluna"], "dplyr", "mutate"),
                (w._tr("block_arrange"), "statblocks.ArrangeNode", ["arrange", "ordenar"], "dplyr", "arrange"),
                (w._tr("block_join"), "statblocks.JoinNode", ["join", "merge"], "dplyr", "inner_join"),
                (w._tr("block_pivot_longer"), "statblocks.PivotLongerNode", ["pivot", "long"], "tidyr", "pivot_longer"),
                (w._tr("block_pivot_wider"), "statblocks.PivotWiderNode", ["pivot", "wide"], "tidyr", "pivot_wider"),
            ]),
            (w._tr("cat_plots"), [
                (w._tr("block_scatter_plot"), "statblocks.ScatterPlotNode", ["scatter", "plot"], "graphics", "plot"),
                (w._tr("block_histogram"), "statblocks.HistogramNode", ["histogram"], "graphics", "hist"),
                (w._tr("block_box_plot"), "statblocks.BoxPlotNode", ["boxplot"], "graphics", "boxplot"),
                (w._tr("block_bar_chart"), "statblocks.BarChartNode", ["bar", "barras"], "graphics", "barplot"),
                (w._tr("block_line_plot"), "statblocks.LinePlotNode", ["line", "linha"], "graphics", "plot"),
                (w._tr("block_heatmap"), "statblocks.HeatmapNode", ["heatmap", "calor"], "stats", "heatmap"),
                (w._tr("block_pie_chart"), "statblocks.PieChartNode", ["pizza", "pie", "categoria"], "graphics", "pie"),
                (w._tr("block_bubble_plot"), "statblocks.BubblePlotNode", ["bolha", "bubble"], "graphics", "symbols"),
                (w._tr("block_pairs_plot"), "statblocks.PairsPlotNode", ["pares", "pairs", "multidimensional"], "graphics", "pairs"),
                (w._tr("block_violin_plot"), "statblocks.ViolinPlotNode", ["violin", "violino"], "ggplot2", "geom_violin"),
                (w._tr("block_density_plot"), "statblocks.DensityPlotNode", ["density", "densidade"], "ggplot2", "geom_density"),
            ]),
            (w._tr("cat_stats"), [
                (w._tr("block_descriptive_stats"), "statblocks.DescriptiveStatsNode", ["media", "summary"], "base", "summary"),
                (w._tr("block_linear_regression"), "statblocks.LinearRegressionNode", ["regress"], "stats", "lm"),
                (w._tr("block_correlation"), "statblocks.CorrelationNode", ["correlation", "correlacao"], "stats", "cor"),
                (w._tr("block_t_test"), "statblocks.TTestNode", ["t-test", "ttest"], "stats", "t.test"),
                (w._tr("block_anova"), "statblocks.AnovaNode", ["anova"], "stats", "aov"),
                (w._tr("block_pca"), "statblocks.PCANode", ["pca"], "stats", "prcomp"),
                (w._tr("block_chi_square"), "statblocks.ChiSquareNode", ["chi", "chisq"], "stats", "chisq.test"),
                (w._tr("block_time_series"), "statblocks.TimeSeriesNode", ["time", "serie", "ts"], "stats", "ts"),
                (w._tr("block_kmeans"), "statblocks.KMeansNode", ["kmeans", "cluster"], "stats", "kmeans"),
            ]),
            (w._tr("cat_export"), [
                (w._tr("block_export_table_csv"), "statblocks.ExportTableCSVNode", ["export", "csv"], "utils", "write.csv"),
                (w._tr("block_export_table_txt"), "statblocks.ExportTableTXTNode", ["export", "txt"], "utils", "write.table"),
                (w._tr("block_export_table_pdf"), "statblocks.ExportTablePDFNode", ["export", "pdf"], "gridExtra", "grid.table"),
            ]),
            ]

            for nome_cat, itens in categorias:
                categoria_id = self.normalizar_categoria(nome_cat)
                self.adicionar_header_categoria(nome_cat, categoria_id)
                icon_path = icon_map.get(nome_cat)
                icon = QIcon(str(icon_path)) if icon_path and icon_path.exists() else w._category_icons.get(categoria_id, QIcon())
                for nome, node_type, keywords, help_pkg, help_func in itens:
                    item = QListWidgetItem(nome)
                    item.setData(Qt.UserRole, {"type": node_type, "keywords": keywords, "is_header": False, "help_pkg": help_pkg, "help_func": help_func, "category": categoria_id})
                    item.setData(self.SEARCH_TEXT_ROLE, " ".join([nome, *keywords]).lower())
                    if not icon.isNull():
                        item.setIcon(icon)
                    dica = dicas_man.get(node_type, "Bloco do BGR.")
                    w._node_help_map[node_type] = dica
                    item.setToolTip(self.tooltip_bloco(node_type, nome, help_pkg, help_func))
                    w._blocks_list.addItem(item)

            if w._auto_functions_map:
                cat_pacotes = "pacotes"
                gerador = RBlockGenerator()
                for pacote, funcoes in w._auto_functions_map.items():
                    self.adicionar_header_categoria(w._tr("auto_package_label", package=pacote), cat_pacotes)
                    grupos: dict[str, list[dict]] = {}
                    for func in funcoes:
                        cat = func.get("category") or "Outros"
                        grupos.setdefault(cat, []).append(func)
                    for categoria_nome, funcs in sorted(grupos.items()):
                        self.adicionar_header_categoria(
                            f"{pacote}: {w._node_presentation_service.traduzir_categoria_auto(str(categoria_nome))}",
                            cat_pacotes,
                        )
                        for func in funcs:
                            func_name = func.get("name")
                            if not func_name:
                                continue
                            class_name = gerador.class_name(pacote, func_name)
                            node_type = f"statblocks.{class_name}"
                            w._auto_node_info[node_type] = {
                                "package": pacote,
                                "func": func_name,
                                "category": func.get("category", ""),
                                "args": list(func.get("args", []) or []),
                                "title": func.get("title", ""),
                            }
                            titulo_exibido = w._node_presentation_service.titulo_bloco_auto(pacote, func_name)
                            item = QListWidgetItem(titulo_exibido)
                            keywords = [pacote, func_name.lower()]
                            item.setData(Qt.UserRole, {"type": node_type, "keywords": keywords, "is_header": False, "help_pkg": pacote, "help_func": func_name, "category": cat_pacotes})
                            item.setData(self.SEARCH_TEXT_ROLE, " ".join([titulo_exibido, *keywords]).lower())
                            titulo = str(func.get("title") or "").strip()
                            if titulo:
                                w._node_help_map[node_type] = w._tr("auto_block_generated_title", package=pacote, title=titulo)
                            else:
                                w._node_help_map[node_type] = w._tr("auto_block_generated", package=pacote)
                            item.setToolTip(self.tooltip_bloco(node_type, func_name, pacote, func_name))
                            w._blocks_list.addItem(item)

            self.atualizar_autocomplete_busca()
            self.filtrar_blocos()
        finally:
            w._blocks_list.blockSignals(False)
            w._blocks_list.setUpdatesEnabled(True)

    def tooltip_bloco(
        self,
        node_type: str,
        nome: str,
        help_pkg: str | None = None,
        help_func: str | None = None,
    ) -> str:
        """Retorna tooltip enriquecido com cache para reduzir custo da sidebar."""
        w = self._window
        cache = getattr(w, "_block_tooltip_cache", None)
        if cache is None:
            cache = {}
            w._block_tooltip_cache = cache
        key = (w._ui_language, node_type, nome, help_pkg or "", help_func or "")
        if key not in cache:
            cache[key] = w._resumo_inteligente_bloco(node_type, nome, help_pkg, help_func)
        return cache[key]

    def adicionar_header_categoria(self, titulo: str, categoria_id: str | None = None) -> None:
        """Adiciona um cabecalho de categoria na lista."""
        w = self._window
        if categoria_id is None:
            categoria_id = self.normalizar_categoria(titulo)
        w._category_collapsed.setdefault(categoria_id, False)
        prefixo = "+" if w._category_collapsed.get(categoria_id) else "-"
        header = QListWidgetItem(f"{prefixo} {titulo}")
        font = QFont()
        font.setBold(True)
        header.setFont(font)
        header.setFlags(Qt.ItemIsEnabled)
        header.setData(Qt.UserRole, {"is_header": True, "category": categoria_id, "title": titulo})
        header.setSizeHint(QSize(0, 26))
        icon = w._category_icons.get(categoria_id)
        if icon and not icon.isNull():
            header.setIcon(icon)
        w._blocks_list.addItem(header)

    def normalizar_categoria(self, titulo: str) -> str:
        """Normaliza nomes de categoria para chaves internas."""
        w = self._window
        if hasattr(w, "_node_registry_service"):
            return w._node_registry_service.normalizar_categoria(titulo)
        try:
            titulo = unicodedata.normalize("NFKD", titulo)
            titulo = "".join(c for c in titulo if ord(c) < 128)
        except Exception:
            pass
        return titulo.replace(" ", "_").lower()

    def ensure_category_icons(self) -> None:
        """Garante icones simples para categorias quando nao houver assets."""
        w = self._window
        if w._category_icons:
            return
        cores = {
            "entradas": (52, 152, 219),
            "transformacoes": (46, 204, 113),
            "graficos": (231, 76, 60),
            "estatistica": (155, 89, 182),
            "exportacao": (241, 196, 15),
            "pacotes": (127, 140, 141),
        }
        icon_dir = Path("output") / "ui_icons"
        icon_dir.mkdir(parents=True, exist_ok=True)
        for key, (r, g, b) in cores.items():
            path_icon = icon_dir / f"cat_{key}.png"
            if not path_icon.exists():
                pixmap = QPixmap(14, 14)
                pixmap.fill(Qt.transparent)
                painter = QPainter(pixmap)
                painter.setRenderHint(QPainter.Antialiasing)
                painter.setPen(Qt.NoPen)
                painter.setBrush(QColor(r, g, b))
                painter.drawRoundedRect(1, 1, 12, 12, 3, 3)
                painter.end()
                pixmap.save(str(path_icon))
            w._category_icons[key] = QIcon(str(path_icon))

    def on_block_list_clicked(self, item: QListWidgetItem) -> None:
        """Permite recolher/expandir categorias ao clicar no cabecalho."""
        data = item.data(Qt.UserRole) or {}
        if not data.get("is_header"):
            return
        categoria_id = data.get("category")
        if not categoria_id:
            return
        w = self._window
        w._category_collapsed[categoria_id] = not w._category_collapsed.get(categoria_id, False)
        prefixo = "+" if w._category_collapsed[categoria_id] else "-"
        titulo = data.get("title") or item.text().lstrip("+- ")
        item.setText(f"{prefixo} {titulo}")
        self.filtrar_blocos()

    def atualizar_autocomplete_busca(self) -> None:
        """Atualiza o autocomplete da busca com nomes e palavras-chave."""
        w = self._window
        termos = []
        for i in range(w._blocks_list.count()):
            item = w._blocks_list.item(i)
            data = item.data(Qt.UserRole) or {}
            if data.get("is_header"):
                continue
            termos.append(item.text())
            termos.extend(data.get("keywords", []))
        termos = sorted({t for t in termos if t})
        model = QStringListModel(termos)
        if w._search_completer is not None:
            w._search_completer.setModel(model)

    def expandir_busca(self, texto: str) -> list[str]:
        """Expande o texto de busca com sinonimos e regras simples."""
        texto = (texto or "").lower()
        termos: set[str] = set()
        for part in re.split(r"[\s,;]+", texto):
            if part:
                termos.add(part)
        regras = {
            "comparar grupos": ["anova", "box", "t-test", "ttest"],
            "diferenca": ["anova", "t-test"],
            "correlacao": ["correlation", "scatter"],
            "tendencia": ["line", "regression"],
            "proporcao": ["pie", "bar"],
            "percentual": ["pie", "bar"],
            "multidimensional": ["pairs", "heat", "bubble"],
            "muitas colunas": ["pairs", "heat", "bubble"],
        }
        for frase, extra in regras.items():
            if frase in texto:
                termos.update(extra)
        return sorted(termos)

    def filtrar_blocos(self) -> None:
        """Filtra blocos por nome, palavra-chave e categoria."""
        w = self._window
        texto = w._search_input.text().strip().lower()
        termos = self.expandir_busca(texto)
        categoria_filtro = "all"
        if hasattr(w, "_category_filter"):
            categoria_filtro = w._category_filter.currentData() or "all"
        categoria_id = None if categoria_filtro == "all" else self.normalizar_categoria(str(categoria_filtro))
        for i in range(w._blocks_list.count()):
            item = w._blocks_list.item(i)
            data = item.data(Qt.UserRole) or {}
            if data.get("is_header"):
                continue
            conteudo = item.data(self.SEARCH_TEXT_ROLE) or " ".join([item.text(), *data.get("keywords", [])]).lower()
            hidden = not any(term and term in conteudo for term in termos) if texto else False
            item_cat = data.get("category")
            if categoria_id and item_cat != categoria_id:
                hidden = True
            if item_cat and w._category_collapsed.get(item_cat, False):
                hidden = True
            item.setHidden(hidden)
        header_item = None
        header_has_visible = False
        for i in range(w._blocks_list.count()):
            item = w._blocks_list.item(i)
            data = item.data(Qt.UserRole) or {}
            if data.get("is_header"):
                if header_item is not None:
                    header_item.setHidden(not header_has_visible)
                header_item = item
                header_has_visible = False
                continue
            if not item.isHidden():
                header_has_visible = True
        if header_item is not None:
            header_item.setHidden(not header_has_visible)

    def adicionar_no_selecionado(self, item: QListWidgetItem | None = None) -> None:
        """Cria o no selecionado na lista."""
        w = self._window
        if item is None:
            item = w._blocks_list.currentItem()
        if item is None:
            return
        data = item.data(Qt.UserRole) or {}
        if data.get("is_header"):
            return
        node_type = data.get("type")
        if not node_type:
            return
        try:
            w._package_service.garantir_no_auto_registrado(str(node_type))
            w.graph.create_node(node_type)
        except Exception as exc:
            try:
                w._registrar_erro_inicializacao(f"Falha ao criar bloco {node_type}: {exc}")
            except Exception:
                pass
            QMessageBox.critical(
                w,
                w._tr("pipeline_title"),
                w._tr("block_create_failed", block=str(item.text()), error=str(exc)),
            )

    def on_block_list_selected(self) -> None:
        """Atualiza o painel de dicas ao selecionar um bloco na lista."""
        w = self._window
        item = w._blocks_list.currentItem()
        if not item:
            return
        data = item.data(Qt.UserRole) or {}
        if data.get("is_header"):
            return
        node_type = data.get("type", "")
        w._help_controller.mostrar_dica_bloco(
            node_type,
            item.text(),
            item.toolTip(),
            help_pkg=data.get("help_pkg"),
            help_func=data.get("help_func"),
        )
