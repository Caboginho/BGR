"""
Autor: George Silva Alves
Data: 21/03/2026
Descricao: Centraliza exemplos praticos, templates visuais e textos orientativos do BGR.
"""

from __future__ import annotations

from functools import partial

from PySide6.QtGui import QAction


class ExamplesService:
    """Gerencia exemplos prontos e exemplos praticos exibidos pela interface."""

    def __init__(self, window) -> None:
        self._window = window

    def exemplo_pratico(self, node_type: str) -> str:
        """Retorna um exemplo pratico usando bases reais da pasta data."""
        exemplos = {
            "statblocks.LoadCSVNode": "- Use: botany_iris.csv se o arquivo estiver em data/ ou em dados_usuario/data/.\n- Tambem aceita caminho completo, ex: C:/Bases/botany_iris.csv.",
            "statblocks.LoadTXTNode": '- Use: environment_airquality.txt com sep = "\\t" em data/ ou dados_usuario/data/.',
            "statblocks.LoadTSVNode": "- Use: environment_airquality.tsv em data/ ou dados_usuario/data/.",
            "statblocks.LoadJSONNode": "- Ex: botany_iris.json em data/ ou dados_usuario/data/ para explorar especies e medidas.",
            "statblocks.LoadSQLNode": "- Ex: dados_usuario/data/minha_base.db com SELECT * FROM tabela.\n- Tambem pode usar data/dentistry_toothgrowth.db.",
            "statblocks.FilterNode": "- Ex: condition = Ozone > 20 (usando data/environment_airquality.csv).",
            "statblocks.SelectColumnsNode": "- Ex: columns = Sepal.Length,Petal.Length,Species (data/botany_iris.csv).",
            "statblocks.RemoveNANode": "- Ex: columns = Ozone,Solar.R (data/environment_airquality.csv).",
            "statblocks.GroupByNode": "- Ex: columns = Type,Treatment,variavel (data/ecology_co2.csv).",
            "statblocks.MutateNode": "- Ex: expression = media_valor = mean(valor, na.rm=TRUE).",
            "statblocks.ArrangeNode": "- Ex: columns = Time (data/animal_chickweight.csv).",
            "statblocks.JoinNode": "- Ex: junte duas selecoes de data/botany_iris.csv por sample_id.",
            "statblocks.PivotLongerNode": "- Ex: columns = conc,uptake (data/ecology_co2.csv).",
            "statblocks.PivotWiderNode": "- Ex: names_from = variavel, values_from = media_valor.",
            "statblocks.ScatterPlotNode": "- Ex: x=Sepal.Length, y=Petal.Length (data/botany_iris.csv).",
            "statblocks.HistogramNode": "- Ex: column=waiting (data/geology_faithful.csv).",
            "statblocks.BoxPlotNode": "- Ex: x=dose_group, y=len (data/dentistry_toothgrowth.csv).",
            "statblocks.BarChartNode": "- Ex: x=group (data/agronomy_plantgrowth.csv).",
            "statblocks.LinePlotNode": "- Ex: x=Time, y=weight (data/animal_chickweight.csv).",
            "statblocks.HeatmapNode": "- Ex: columns = Murder,Assault,UrbanPop,Rape (data/criminology_usarrests.csv).",
            "statblocks.PieChartNode": "- Ex: labels=group (data/agronomy_plantgrowth.csv).",
            "statblocks.BubblePlotNode": "- Ex: x=wt, y=mpg, size=hp (data/automotive_mtcars.csv).",
            "statblocks.PairsPlotNode": "- Ex: columns=Sepal.Length,Sepal.Width,Petal.Length,Petal.Width (data/botany_iris.csv).",
            "statblocks.ViolinPlotNode": "- Ex: x=dose_group, y=len (data/dentistry_toothgrowth.csv).",
            "statblocks.DensityPlotNode": "- Ex: x=weight, group=group (data/agronomy_plantgrowth.csv).",
            "statblocks.DescriptiveStatsNode": "- Ex: column=waiting (data/geology_faithful.csv).",
            "statblocks.LinearRegressionNode": "- Ex: x=wt, y=mpg (data/automotive_mtcars.csv).",
            "statblocks.CorrelationNode": "- Ex: columns = Murder,Assault,UrbanPop,Rape (data/criminology_usarrests.csv).",
            "statblocks.TTestNode": "- Ex: formula = len ~ supp (data/dentistry_toothgrowth.csv).",
            "statblocks.AnovaNode": "- Ex: formula = len ~ dose_group (data/dentistry_toothgrowth.csv).",
            "statblocks.PCANode": "- Ex: columns = Murder,Assault,UrbanPop,Rape (data/criminology_usarrests.csv).",
            "statblocks.ChiSquareNode": "- Ex: x=supp, y=dose_group (data/dentistry_toothgrowth.csv).",
            "statblocks.KMeansNode": "- Ex: columns=Sepal.Length,Sepal.Width,Petal.Length (data/botany_iris.csv).",
            "statblocks.TimeSeriesNode": "- Ex: column=weight (data/animal_chickweight.csv).",
            "statblocks.ExportTableCSVNode": "- Ex: file_path = dados_usuario/exportacoes/resultado_real.csv",
            "statblocks.ExportTableTXTNode": "- Ex: file_path = dados_usuario/exportacoes/resultado_real.txt",
            "statblocks.ExportTablePDFNode": "- Ex: file_path = dados_usuario/exportacoes/resultado_real.pdf",
            "statblocks.LoadXLSXNode": "- Use: automotive_mtcars.xlsx com sheet = 1 para a primeira aba.\n- O preview retorna sempre uma tabela.",
            "statblocks.LoadExcelNode": "- Use: automotive_mtcars.xlsx com sheet = 1 para a primeira aba.",
        }
        return exemplos.get(node_type, "- Ex: utilize arquivos em data/ ou em dados_usuario/data/.")

    def popular_menu_exemplos(self, menu_exemplos) -> None:
        """Centraliza todos os exemplos da aplicacao no menu Ajuda."""
        w = self._window
        acoes_fixas = [
            ("Carregar Exemplo Visual" if w._ui_language == "pt-BR" else "Load Visual Example", self.carregar_exemplo_visual),
            ("Exemplo ANOVA (ToothGrowth)" if w._ui_language == "pt-BR" else "ANOVA Example (ToothGrowth)", self.carregar_exemplo_anova),
            ("Exemplo Heatmap (USArrests)" if w._ui_language == "pt-BR" else "Heatmap Example (USArrests)", self.carregar_exemplo_heatmap),
        ]
        for nome, fn in acoes_fixas:
            acao = QAction(nome, w)
            acao.triggered.connect(fn)
            menu_exemplos.addAction(acao)

        menu_exemplos.addSeparator()
        atalhos = [
            ("Exemplo Iris (Scatter + Regressao)" if w._ui_language == "pt-BR" else "Iris Example (Scatter + Regression)", self.exemplo_plants),
            ("Exemplo USArrests (Heatmap + PCA)" if w._ui_language == "pt-BR" else "USArrests Example (Heatmap + PCA)", self.exemplo_big_table),
            ("Exemplo PlantGrowth (Bar Chart)", self.exemplo_grade),
            ("Exemplo Faithful (Histogram)", self.exemplo_test),
            ("Exemplo ToothGrowth (Boxplot)", self.exemplo_example),
        ]
        for nome, fn in atalhos:
            acao = QAction(nome, w)
            acao.triggered.connect(fn)
            menu_exemplos.addAction(acao)

        menu_exemplos.addSeparator()
        exemplos_10 = [
            ("01 - Meio Ambiente (Filtro/NA/Regressao)" if w._ui_language == "pt-BR" else "01 - Environment (Filter/NA/Regression)", self.exemplo_01_csv_completo),
            ("02 - Odontologia (ANOVA/T-Test)" if w._ui_language == "pt-BR" else "02 - Dentistry (ANOVA/T-Test)", self.exemplo_02_comparar_grupos),
            ("03 - Agronomia (Distribuicao e Proporcao)" if w._ui_language == "pt-BR" else "03 - Agronomy (Distribution and Proportion)", self.exemplo_03_distribuicao),
            ("04 - Criminologia (PCA/KMeans/Heatmap)" if w._ui_language == "pt-BR" else "04 - Criminology (PCA/KMeans/Heatmap)", self.exemplo_04_multivariado),
            ("05 - Zootecnia (Serie Temporal + Linha)" if w._ui_language == "pt-BR" else "05 - Animal Science (Time Series + Line)", self.exemplo_05_series_e_linha),
            ("06 - Ecologia (Pivot + Group + Mutate)" if w._ui_language == "pt-BR" else "06 - Ecology (Pivot + Group + Mutate)", self.exemplo_06_pivot_group),
            ("07 - Botanica (Join + Exportacoes)" if w._ui_language == "pt-BR" else "07 - Botany (Join + Exports)", self.exemplo_07_join_export),
            ("08 - Entradas Reais (TXT/TSV/XLSX/JSON)" if w._ui_language == "pt-BR" else "08 - Real Inputs (TXT/TSV/XLSX/JSON)", self.exemplo_08_entradas_locais),
            ("09 - SQL + API + Sheets", self.exemplo_09_sql_api_sheets),
            ("10 - Transporte + Sociologia (Bubble + Chi-Square)" if w._ui_language == "pt-BR" else "10 - Transport + Sociology (Bubble + Chi-Square)", self.exemplo_10_bubble_chi),
        ]
        for nome, fn in exemplos_10:
            acao = QAction(nome, w)
            acao.triggered.connect(fn)
            menu_exemplos.addAction(acao)

        definicoes = self.exemplos_blocos_definicoes()
        if definicoes.get("plots") or definicoes.get("stats"):
            menu_exemplos.addSeparator()
        for exemplo in definicoes.get("plots", []):
            acao = QAction(exemplo.get("label", "Plot"), w)
            acao.triggered.connect(partial(self.carregar_exemplo_bloco, exemplo))
            menu_exemplos.addAction(acao)
        for exemplo in definicoes.get("stats", []):
            acao = QAction(exemplo.get("label", "Stats"), w)
            acao.triggered.connect(partial(self.carregar_exemplo_bloco, exemplo))
            menu_exemplos.addAction(acao)

    def exemplos_blocos_definicoes(self) -> dict[str, list[dict]]:
        """Define exemplos prontos para cada bloco usando bases reais."""
        return {
            "plots": [
                {"label": "Scatter Plot (botany_iris.csv)", "type": "statblocks.ScatterPlotNode", "file": "botany_iris.csv", "props": {"x": "Sepal.Length", "y": "Petal.Length"}},
                {"label": "Histogram (geology_faithful.csv)", "type": "statblocks.HistogramNode", "file": "geology_faithful.csv", "props": {"column": "waiting"}},
                {"label": "Box Plot (dentistry_toothgrowth.csv)", "type": "statblocks.BoxPlotNode", "file": "dentistry_toothgrowth.csv", "props": {"x": "dose_group", "y": "len"}},
                {"label": "Bar Chart (agronomy_plantgrowth.csv)", "type": "statblocks.BarChartNode", "file": "agronomy_plantgrowth.csv", "props": {"x": "group"}},
                {"label": "Line Plot (animal_chickweight.csv)", "type": "statblocks.LinePlotNode", "file": "animal_chickweight.csv", "props": {"x": "Time", "y": "weight"}},
                {"label": "Heatmap (criminology_usarrests.csv)", "type": "statblocks.HeatmapNode", "file": "criminology_usarrests.csv", "props": {"columns": "Murder,Assault,UrbanPop,Rape"}},
                {"label": "Pie Chart (sociology_titanic.csv)", "type": "statblocks.PieChartNode", "file": "sociology_titanic.csv", "props": {"labels": "Class"}},
                {"label": "Bubble Plot (automotive_mtcars.csv)", "type": "statblocks.BubblePlotNode", "file": "automotive_mtcars.csv", "props": {"x": "wt", "y": "mpg", "size": "hp"}},
                {"label": "Pairs Plot (botany_iris.csv)", "type": "statblocks.PairsPlotNode", "file": "botany_iris.csv", "props": {"columns": "Sepal.Length,Sepal.Width,Petal.Length,Petal.Width"}},
                {"label": "Violin Plot (dentistry_toothgrowth.csv)", "type": "statblocks.ViolinPlotNode", "file": "dentistry_toothgrowth.csv", "props": {"x": "dose_group", "y": "len"}},
                {"label": "Density Plot (agronomy_plantgrowth.csv)", "type": "statblocks.DensityPlotNode", "file": "agronomy_plantgrowth.csv", "props": {"x": "weight", "group": "group"}},
            ],
            "stats": [
                {"label": "Descriptive Stats (geology_faithful.csv)", "type": "statblocks.DescriptiveStatsNode", "file": "geology_faithful.csv", "props": {"column": "waiting"}},
                {"label": "Linear Regression (automotive_mtcars.csv)", "type": "statblocks.LinearRegressionNode", "file": "automotive_mtcars.csv", "props": {"x": "wt", "y": "mpg"}},
                {"label": "Correlation (criminology_usarrests.csv)", "type": "statblocks.CorrelationNode", "file": "criminology_usarrests.csv", "props": {"columns": "Murder,Assault,UrbanPop,Rape"}},
                {"label": "T-Test (dentistry_toothgrowth.csv)", "type": "statblocks.TTestNode", "file": "dentistry_toothgrowth.csv", "props": {"formula": "len ~ supp"}},
                {"label": "ANOVA (dentistry_toothgrowth.csv)", "type": "statblocks.AnovaNode", "file": "dentistry_toothgrowth.csv", "props": {"formula": "len ~ dose_group"}},
                {"label": "PCA (criminology_usarrests.csv)", "type": "statblocks.PCANode", "file": "criminology_usarrests.csv", "props": {"columns": "Murder,Assault,UrbanPop,Rape"}},
                {"label": "Chi-Square (dentistry_toothgrowth.csv)", "type": "statblocks.ChiSquareNode", "file": "dentistry_toothgrowth.csv", "props": {"x": "supp", "y": "dose_group"}},
                {"label": "K-Means (botany_iris.csv)", "type": "statblocks.KMeansNode", "file": "botany_iris.csv", "props": {"columns": "Sepal.Length,Sepal.Width,Petal.Length", "centers": "3"}},
                {"label": "Time Series (animal_chickweight.csv)", "type": "statblocks.TimeSeriesNode", "file": "animal_chickweight.csv", "props": {"column": "weight", "frequency": "1"}},
            ],
        }

    def limpar_para_exemplo(self) -> None:
        """Limpa o canvas e prepara a interface para um exemplo."""
        w = self._window
        with w._graph_controller.suspender_atualizacoes_canvas():
            w.graph.clear_session()
        w.script_view.clear()
        w._set_active(False)

    def reaplicar_propriedades_exemplo(self) -> None:
        """Reaplica propriedades de exemplo apos carregar combos e contexto."""
        w = self._window
        for node in w.graph.all_nodes():
            props_exemplo = getattr(node, "_example_props", None)
            if not isinstance(props_exemplo, dict) or not props_exemplo:
                continue
            for key, value in props_exemplo.items():
                try:
                    node.set_property(key, value, push_undo=False)
                except Exception:
                    continue

    def finalizar_carregamento_exemplo(self, no_base: object | None) -> None:
        """Atualiza preview, combos e contexto apos montar um exemplo."""
        w = self._window
        if no_base is not None and getattr(no_base, "IS_TABLE_INPUT", False):
            w._preview_service.carregar_tabela_preview(no_base)
        w._data_context_service.atualizar_combos_para_todos()
        self.reaplicar_propriedades_exemplo()
        w._atualizar_pipeline_viewer()
        w._set_active(False)

    def criar_no_exemplo(
        self,
        node_type: str,
        pos: list[int],
        props: dict[str, str] | None = None,
    ) -> object:
        """Cria um no com posicao e propriedades de exemplo."""
        w = self._window
        node = w.graph.create_node(node_type)
        node.set_property("pos", pos, push_undo=False)
        node._example_props = dict(props or {})
        for key, value in node._example_props.items():
            node.set_property(key, value, push_undo=False)
        return node

    def conectar(self, src: object, out_name: str, dst: object, in_name: str) -> None:
        """Conecta duas portas se existirem."""
        out_port = src.get_output(out_name)
        in_port = dst.get_input(in_name)
        if out_port and in_port:
            out_port.connect_to(in_port)

    def carregar_exemplo_bloco(self, exemplo: dict) -> None:
        """Carrega um exemplo simples para um bloco especifico."""
        w = self._window
        self.limpar_para_exemplo()
        with w._graph_controller.suspender_atualizacoes_canvas():
            load = w.graph.create_node("statblocks.LoadCSVNode")
            load.set_property("file_path", exemplo.get("file", ""), push_undo=False)
            load.set_property("pos", [0, 0], push_undo=False)
            bloco = w.graph.create_node(exemplo.get("type", ""))
            bloco.set_property("pos", [280, 0], push_undo=False)
            for key, value in (exemplo.get("props") or {}).items():
                bloco.set_property(key, value, push_undo=False)
            self.conectar(load, "data", bloco, "data")
            load._example_props = {"file_path": exemplo.get("file", "")}
            bloco._example_props = dict(exemplo.get("props") or {})
        self.finalizar_carregamento_exemplo(load)

    def carregar_exemplo_visual(self) -> None:
        """Carrega um fluxo visual simples com uma base botanica real."""
        w = self._window
        with w._graph_controller.suspender_atualizacoes_canvas():
            w.graph.clear_session()
        w.script_view.clear()
        with w._graph_controller.suspender_atualizacoes_canvas():
            load = w.graph.create_node("statblocks.LoadCSVNode")
            load.set_property("file_path", "botany_iris.csv", push_undo=False)
            load.set_property("pos", [0, 0], push_undo=False)
            scatter = w.graph.create_node("statblocks.ScatterPlotNode")
            scatter.set_property("x", "Sepal.Length", push_undo=False)
            scatter.set_property("y", "Petal.Length", push_undo=False)
            scatter.set_property("pos", [260, -40], push_undo=False)
            lm = w.graph.create_node("statblocks.LinearRegressionNode")
            lm.set_property("x", "Sepal.Length", push_undo=False)
            lm.set_property("y", "Petal.Length", push_undo=False)
            lm.set_property("pos", [260, 140], push_undo=False)
            out_port = load.get_output("data")
            if out_port:
                out_port.connect_to(scatter.get_input("data"))
                out_port.connect_to(lm.get_input("data"))
            load._example_props = {"file_path": "botany_iris.csv"}
            scatter._example_props = {"x": "Sepal.Length", "y": "Petal.Length"}
            lm._example_props = {"x": "Sepal.Length", "y": "Petal.Length"}
        self.finalizar_carregamento_exemplo(load)

    def carregar_exemplo_anova(self) -> None:
        """Fluxo ANOVA com dados reais de odontologia."""
        w = self._window
        with w._graph_controller.suspender_atualizacoes_canvas():
            w.graph.clear_session()
        w.script_view.clear()
        with w._graph_controller.suspender_atualizacoes_canvas():
            load = w.graph.create_node("statblocks.LoadCSVNode")
            load.set_property("file_path", "dentistry_toothgrowth.csv", push_undo=False)
            load.set_property("pos", [0, 0], push_undo=False)
            select = w.graph.create_node("statblocks.SelectColumnsNode")
            select.set_property("columns", "len,dose_group,supp", push_undo=False)
            select.set_property("pos", [240, 0], push_undo=False)
            anova = w.graph.create_node("statblocks.AnovaNode")
            anova.set_property("formula", "len ~ dose_group", push_undo=False)
            anova.set_property("pos", [480, -40], push_undo=False)
            box = w.graph.create_node("statblocks.BoxPlotNode")
            box.set_property("x", "dose_group", push_undo=False)
            box.set_property("y", "len", push_undo=False)
            box.set_property("pos", [480, 120], push_undo=False)
            load.get_output("data").connect_to(select.get_input("data"))
            select.get_output("data").connect_to(anova.get_input("data"))
            select.get_output("data").connect_to(box.get_input("data"))
            load._example_props = {"file_path": "dentistry_toothgrowth.csv"}
            select._example_props = {"columns": "len,dose_group,supp"}
            anova._example_props = {"formula": "len ~ dose_group"}
            box._example_props = {"x": "dose_group", "y": "len"}
        self.finalizar_carregamento_exemplo(load)

    def carregar_exemplo_heatmap(self) -> None:
        """Fluxo Heatmap com dados reais de criminologia."""
        w = self._window
        with w._graph_controller.suspender_atualizacoes_canvas():
            w.graph.clear_session()
        w.script_view.clear()
        with w._graph_controller.suspender_atualizacoes_canvas():
            load = w.graph.create_node("statblocks.LoadCSVNode")
            load.set_property("file_path", "criminology_usarrests.csv", push_undo=False)
            load.set_property("pos", [0, 0], push_undo=False)
            select = w.graph.create_node("statblocks.SelectColumnsNode")
            select.set_property("columns", "Murder,Assault,UrbanPop,Rape", push_undo=False)
            select.set_property("pos", [240, 0], push_undo=False)
            heat = w.graph.create_node("statblocks.HeatmapNode")
            heat.set_property("columns", "Murder,Assault,UrbanPop,Rape", push_undo=False)
            heat.set_property("pos", [480, 0], push_undo=False)
            load.get_output("data").connect_to(select.get_input("data"))
            select.get_output("data").connect_to(heat.get_input("data"))
            load._example_props = {"file_path": "criminology_usarrests.csv"}
            select._example_props = {"columns": "Murder,Assault,UrbanPop,Rape"}
            heat._example_props = {"columns": "Murder,Assault,UrbanPop,Rape"}
        self.finalizar_carregamento_exemplo(load)

    def exemplo_plants(self) -> None:
        """Exemplo rapido com iris."""
        self.carregar_exemplo_visual()

    def exemplo_big_table(self) -> None:
        """Exemplo com USArrests: heatmap e PCA."""
        w = self._window
        with w._graph_controller.suspender_atualizacoes_canvas():
            w.graph.clear_session()
        w.script_view.clear()
        with w._graph_controller.suspender_atualizacoes_canvas():
            load = w.graph.create_node("statblocks.LoadCSVNode")
            load.set_property("file_path", "criminology_usarrests.csv", push_undo=False)
            load.set_property("pos", [0, 0], push_undo=False)
            heat = w.graph.create_node("statblocks.HeatmapNode")
            heat.set_property("columns", "Murder,Assault,UrbanPop,Rape", push_undo=False)
            heat.set_property("pos", [260, -40], push_undo=False)
            pca = w.graph.create_node("statblocks.PCANode")
            pca.set_property("columns", "Murder,Assault,UrbanPop,Rape", push_undo=False)
            pca.set_property("pos", [260, 140], push_undo=False)
            out_port = load.get_output("data")
            if out_port:
                out_port.connect_to(heat.get_input("data"))
                out_port.connect_to(pca.get_input("data"))
            load._example_props = {"file_path": "criminology_usarrests.csv"}
            heat._example_props = {"columns": "Murder,Assault,UrbanPop,Rape"}
            pca._example_props = {"columns": "Murder,Assault,UrbanPop,Rape"}
        self.finalizar_carregamento_exemplo(load)

    def exemplo_grade(self) -> None:
        """Exemplo com PlantGrowth."""
        w = self._window
        with w._graph_controller.suspender_atualizacoes_canvas():
            w.graph.clear_session()
        w.script_view.clear()
        with w._graph_controller.suspender_atualizacoes_canvas():
            load = w.graph.create_node("statblocks.LoadCSVNode")
            load.set_property("file_path", "agronomy_plantgrowth.csv", push_undo=False)
            load.set_property("pos", [0, 0], push_undo=False)
            bar = w.graph.create_node("statblocks.BarChartNode")
            bar.set_property("x", "group", push_undo=False)
            bar.set_property("pos", [260, 0], push_undo=False)
            out_port = load.get_output("data")
            if out_port:
                out_port.connect_to(bar.get_input("data"))
            load._example_props = {"file_path": "agronomy_plantgrowth.csv"}
            bar._example_props = {"x": "group"}
        self.finalizar_carregamento_exemplo(load)

    def exemplo_test(self) -> None:
        """Exemplo com faithful."""
        w = self._window
        with w._graph_controller.suspender_atualizacoes_canvas():
            w.graph.clear_session()
        w.script_view.clear()
        with w._graph_controller.suspender_atualizacoes_canvas():
            load = w.graph.create_node("statblocks.LoadCSVNode")
            load.set_property("file_path", "geology_faithful.csv", push_undo=False)
            load.set_property("pos", [0, 0], push_undo=False)
            hist = w.graph.create_node("statblocks.HistogramNode")
            hist.set_property("column", "waiting", push_undo=False)
            hist.set_property("pos", [260, 0], push_undo=False)
            out_port = load.get_output("data")
            if out_port:
                out_port.connect_to(hist.get_input("data"))
            load._example_props = {"file_path": "geology_faithful.csv"}
            hist._example_props = {"column": "waiting"}
        self.finalizar_carregamento_exemplo(load)

    def exemplo_example(self) -> None:
        """Exemplo com ToothGrowth."""
        w = self._window
        with w._graph_controller.suspender_atualizacoes_canvas():
            w.graph.clear_session()
        w.script_view.clear()
        with w._graph_controller.suspender_atualizacoes_canvas():
            load = w.graph.create_node("statblocks.LoadCSVNode")
            load.set_property("file_path", "dentistry_toothgrowth.csv", push_undo=False)
            load.set_property("pos", [0, 0], push_undo=False)
            box = w.graph.create_node("statblocks.BoxPlotNode")
            box.set_property("x", "dose_group", push_undo=False)
            box.set_property("y", "len", push_undo=False)
            box.set_property("pos", [260, 0], push_undo=False)
            out_port = load.get_output("data")
            if out_port:
                out_port.connect_to(box.get_input("data"))
            load._example_props = {"file_path": "dentistry_toothgrowth.csv"}
            box._example_props = {"x": "dose_group", "y": "len"}
        self.finalizar_carregamento_exemplo(load)

    def exemplo_01_csv_completo(self) -> None:
        """Exemplo completo com base ambiental real, filtro e regressao."""
        self.limpar_para_exemplo()
        load = self.criar_no_exemplo("statblocks.LoadCSVNode", [0, 0], {"file_path": "environment_airquality.csv"})
        filtro = self.criar_no_exemplo("statblocks.FilterNode", [240, 0], {"condition": "Ozone > 20"})
        remove_na = self.criar_no_exemplo("statblocks.RemoveNANode", [480, 0], {"columns": "Ozone,Solar.R"})
        scatter = self.criar_no_exemplo("statblocks.ScatterPlotNode", [740, -80], {"x": "Wind", "y": "Ozone"})
        regress = self.criar_no_exemplo("statblocks.LinearRegressionNode", [740, 60], {"x": "Wind", "y": "Ozone"})
        desc = self.criar_no_exemplo("statblocks.DescriptiveStatsNode", [740, 200], {"column": "Ozone"})
        self.conectar(load, "data", filtro, "data")
        self.conectar(filtro, "data", remove_na, "data")
        self.conectar(remove_na, "data", scatter, "data")
        self.conectar(remove_na, "data", regress, "data")
        self.conectar(remove_na, "data", desc, "data")
        self.finalizar_carregamento_exemplo(load)

    def exemplo_02_comparar_grupos(self) -> None:
        """Exemplo para comparar grupos com dados reais de odontologia."""
        self.limpar_para_exemplo()
        load = self.criar_no_exemplo("statblocks.LoadCSVNode", [0, 0], {"file_path": "dentistry_toothgrowth.csv"})
        select = self.criar_no_exemplo("statblocks.SelectColumnsNode", [240, 0], {"columns": "len,supp,dose_group"})
        box = self.criar_no_exemplo("statblocks.BoxPlotNode", [520, -80], {"x": "dose_group", "y": "len"})
        anova = self.criar_no_exemplo("statblocks.AnovaNode", [520, 60], {"formula": "len ~ dose_group"})
        ttest = self.criar_no_exemplo("statblocks.TTestNode", [520, 200], {"formula": "len ~ supp"})
        violin = self.criar_no_exemplo("statblocks.ViolinPlotNode", [520, 340], {"x": "dose_group", "y": "len"})
        self.conectar(load, "data", select, "data")
        for alvo in [box, anova, ttest, violin]:
            self.conectar(select, "data", alvo, "data")
        self.finalizar_carregamento_exemplo(load)

    def exemplo_03_distribuicao(self) -> None:
        """Exemplo de distribuicao e proporcao em dados reais de agronomia."""
        self.limpar_para_exemplo()
        load = self.criar_no_exemplo("statblocks.LoadCSVNode", [0, 0], {"file_path": "agronomy_plantgrowth.csv"})
        hist = self.criar_no_exemplo("statblocks.HistogramNode", [260, -120], {"column": "weight"})
        density = self.criar_no_exemplo("statblocks.DensityPlotNode", [260, 20], {"x": "weight", "group": "group"})
        bar = self.criar_no_exemplo("statblocks.BarChartNode", [260, 160], {"x": "group"})
        pie = self.criar_no_exemplo("statblocks.PieChartNode", [260, 300], {"labels": "group"})
        for alvo in [hist, density, bar, pie]:
            self.conectar(load, "data", alvo, "data")
        self.finalizar_carregamento_exemplo(load)

    def exemplo_04_multivariado(self) -> None:
        """Exemplo multivariado com dados reais de criminologia."""
        self.limpar_para_exemplo()
        load = self.criar_no_exemplo("statblocks.LoadCSVNode", [0, 0], {"file_path": "criminology_usarrests.csv"})
        select = self.criar_no_exemplo("statblocks.SelectColumnsNode", [240, 0], {"columns": "Murder,Assault,UrbanPop,Rape"})
        corr = self.criar_no_exemplo("statblocks.CorrelationNode", [520, -160], {"columns": "Murder,Assault,UrbanPop,Rape"})
        heat = self.criar_no_exemplo("statblocks.HeatmapNode", [520, -20], {"columns": "Murder,Assault,UrbanPop,Rape"})
        pca = self.criar_no_exemplo("statblocks.PCANode", [520, 120], {"columns": "Murder,Assault,UrbanPop,Rape"})
        kmeans = self.criar_no_exemplo("statblocks.KMeansNode", [520, 260], {"columns": "Murder,Assault,UrbanPop,Rape", "centers": "3"})
        pairs = self.criar_no_exemplo("statblocks.PairsPlotNode", [520, 400], {"columns": "Murder,Assault,UrbanPop,Rape"})
        self.conectar(load, "data", select, "data")
        for alvo in [corr, heat, pca, kmeans, pairs]:
            self.conectar(select, "data", alvo, "data")
        self.finalizar_carregamento_exemplo(load)

    def exemplo_05_series_e_linha(self) -> None:
        """Exemplo com serie temporal usando dados reais de zootecnia."""
        self.limpar_para_exemplo()
        load = self.criar_no_exemplo("statblocks.LoadCSVNode", [0, 0], {"file_path": "animal_chickweight.csv"})
        filtro = self.criar_no_exemplo("statblocks.FilterNode", [240, 0], {"condition": 'chick_id == "1"'})
        arrange = self.criar_no_exemplo("statblocks.ArrangeNode", [480, 0], {"columns": "Time"})
        line = self.criar_no_exemplo("statblocks.LinePlotNode", [760, -60], {"x": "Time", "y": "weight"})
        ts = self.criar_no_exemplo("statblocks.TimeSeriesNode", [760, 120], {"column": "weight", "frequency": "1"})
        self.conectar(load, "data", filtro, "data")
        self.conectar(filtro, "data", arrange, "data")
        self.conectar(arrange, "data", line, "data")
        self.conectar(arrange, "data", ts, "data")
        self.finalizar_carregamento_exemplo(load)

    def exemplo_06_pivot_group(self) -> None:
        """Exemplo com pivot e agregacao usando dados reais de ecologia."""
        self.limpar_para_exemplo()
        load = self.criar_no_exemplo("statblocks.LoadCSVNode", [0, 0], {"file_path": "ecology_co2.csv"})
        select = self.criar_no_exemplo("statblocks.SelectColumnsNode", [240, 0], {"columns": "Type,Treatment,conc,uptake"})
        pivot_long = self.criar_no_exemplo("statblocks.PivotLongerNode", [480, 0], {"columns": "conc,uptake", "names_to": '"variavel"', "values_to": '"valor"'})
        group = self.criar_no_exemplo("statblocks.GroupByNode", [720, 0], {"columns": "Type,Treatment,variavel"})
        mutate = self.criar_no_exemplo("statblocks.MutateNode", [960, 0], {"expression": "media_valor = mean(valor, na.rm=TRUE)"})
        pivot_wide = self.criar_no_exemplo("statblocks.PivotWiderNode", [1200, 0], {"names_from": "variavel", "values_from": "media_valor"})
        export = self.criar_no_exemplo("statblocks.ExportTableCSVNode", [1440, 0], {"file_path": "dados_usuario/exportacoes/pivot_co2_result.csv"})
        self.conectar(load, "data", select, "data")
        self.conectar(select, "data", pivot_long, "data")
        self.conectar(pivot_long, "data", group, "data")
        self.conectar(group, "data", mutate, "data")
        self.conectar(mutate, "data", pivot_wide, "data")
        self.conectar(pivot_wide, "data", export, "data")
        self.finalizar_carregamento_exemplo(load)

    def exemplo_07_join_export(self) -> None:
        """Exemplo com join e exportacoes a partir da base botanica."""
        self.limpar_para_exemplo()
        left = self.criar_no_exemplo("statblocks.LoadCSVNode", [0, -60], {"file_path": "botany_iris.csv"})
        left_select = self.criar_no_exemplo("statblocks.SelectColumnsNode", [250, -60], {"columns": "sample_id,Species,Sepal.Length"})
        right = self.criar_no_exemplo("statblocks.LoadCSVNode", [0, 140], {"file_path": "botany_iris.csv"})
        right_select = self.criar_no_exemplo("statblocks.SelectColumnsNode", [250, 140], {"columns": "sample_id,Petal.Length,Petal.Width"})
        join = self.criar_no_exemplo("statblocks.JoinNode", [520, 40], {"by": "sample_id", "how": "inner"})
        exp_csv = self.criar_no_exemplo("statblocks.ExportTableCSVNode", [790, -40], {"file_path": "dados_usuario/exportacoes/iris_join_result.csv"})
        exp_txt = self.criar_no_exemplo("statblocks.ExportTableTXTNode", [790, 80], {"file_path": "dados_usuario/exportacoes/iris_join_result.txt"})
        exp_pdf = self.criar_no_exemplo("statblocks.ExportTablePDFNode", [790, 200], {"file_path": "dados_usuario/exportacoes/iris_join_result.pdf"})
        self.conectar(left, "data", left_select, "data")
        self.conectar(right, "data", right_select, "data")
        self.conectar(left_select, "data", join, "left")
        self.conectar(right_select, "data", join, "right")
        self.conectar(join, "data", exp_csv, "data")
        self.conectar(join, "data", exp_txt, "data")
        self.conectar(join, "data", exp_pdf, "data")
        self.finalizar_carregamento_exemplo(left)

    def exemplo_08_entradas_locais(self) -> None:
        """Exemplo com arquivos reais em formatos TSV, TXT, XLSX e JSON."""
        self.limpar_para_exemplo()
        load_tsv = self.criar_no_exemplo("statblocks.LoadTSVNode", [0, -180], {"file_path": "environment_airquality.tsv"})
        hist = self.criar_no_exemplo("statblocks.HistogramNode", [260, -180], {"column": "Ozone"})
        load_txt = self.criar_no_exemplo("statblocks.LoadTXTNode", [0, -20], {"file_path": "environment_airquality.txt", "sep": '"\\t"'})
        scatter = self.criar_no_exemplo("statblocks.ScatterPlotNode", [260, -20], {"x": "Wind", "y": "Ozone"})
        load_xlsx = self.criar_no_exemplo("statblocks.LoadXLSXNode", [0, 140], {"file_path": "automotive_mtcars.xlsx", "sheet": "1"})
        bubble = self.criar_no_exemplo("statblocks.BubblePlotNode", [260, 140], {"x": "wt", "y": "mpg", "size": "hp"})
        load_excel = self.criar_no_exemplo("statblocks.LoadExcelNode", [0, 300], {"file_path": "automotive_mtcars.xlsx", "sheet": "1"})
        desc = self.criar_no_exemplo("statblocks.DescriptiveStatsNode", [260, 300], {"column": "mpg"})
        load_json = self.criar_no_exemplo("statblocks.LoadJSONNode", [0, 460], {"file_path": "botany_iris.json"})
        bar = self.criar_no_exemplo("statblocks.BarChartNode", [260, 460], {"x": "Species"})
        self.conectar(load_tsv, "data", hist, "data")
        self.conectar(load_txt, "data", scatter, "data")
        self.conectar(load_xlsx, "data", bubble, "data")
        self.conectar(load_excel, "data", desc, "data")
        self.conectar(load_json, "data", bar, "data")
        self.finalizar_carregamento_exemplo(load_tsv)

    def exemplo_09_sql_api_sheets(self) -> None:
        """Exemplo reprodutivel com SQL e API local baseados em dados reais."""
        w = self._window
        self.limpar_para_exemplo()
        load_sql = self.criar_no_exemplo(
            "statblocks.LoadSQLNode",
            [0, -100],
            {
                "driver": "RSQLite::SQLite()",
                "connection": 'dbname="dados_usuario/data/dentistry_toothgrowth.db"',
                "query": '"SELECT sample_id, len, supp, dose_group FROM toothgrowth"',
            },
        )
        box = self.criar_no_exemplo("statblocks.BoxPlotNode", [280, -100], {"x": "dose_group", "y": "len"})
        load_api = self.criar_no_exemplo("statblocks.LoadAPINode", [0, 60], {"url": "dados_usuario/data/botany_iris.json"})
        pie = self.criar_no_exemplo("statblocks.PieChartNode", [280, 60], {"labels": "Species"})
        load_json = self.criar_no_exemplo("statblocks.LoadJSONNode", [0, 220], {"file_path": "botany_iris.json"})
        bar = self.criar_no_exemplo("statblocks.BarChartNode", [280, 220], {"x": "Species"})
        self.criar_no_exemplo(
            "statblocks.LoadGoogleSheetsNode",
            [0, 380],
            {
                "sheet_url": "https://docs.google.com/spreadsheets/d/1BxiMVs0XRA5nFMdKvBdBZjgmUUqptlbs74OgvE2upms",
                "sheet_name": '"Class Data"',
            },
        )
        self.conectar(load_sql, "data", box, "data")
        self.conectar(load_api, "data", pie, "data")
        self.conectar(load_json, "data", bar, "data")
        self.finalizar_carregamento_exemplo(load_sql)
        w.statusBar().showMessage(w._tr("example09_status"))

    def exemplo_10_bubble_chi(self) -> None:
        """Exemplo com bubble plot automotivo e qui-quadrado categorico."""
        w = self._window
        self.limpar_para_exemplo()
        w._gerar_blocos_auto(silent=True)
        load_bubble = self.criar_no_exemplo("statblocks.LoadCSVNode", [0, -60], {"file_path": "automotive_mtcars.csv"})
        bubble = self.criar_no_exemplo("statblocks.BubblePlotNode", [280, -60], {"x": "wt", "y": "mpg", "size": "hp"})
        load_chi = self.criar_no_exemplo("statblocks.LoadCSVNode", [0, 160], {"file_path": "dentistry_toothgrowth.csv"})
        chi = self.criar_no_exemplo("statblocks.ChiSquareNode", [280, 160], {"x": "supp", "y": "dose_group"})
        export = self.criar_no_exemplo("statblocks.ExportTableCSVNode", [280, 300], {"file_path": "dados_usuario/exportacoes/toothgrowth_export.csv"})
        try:
            self.criar_no_exemplo("statblocks.StatsAcfBlock", [560, 160], {"plot": "FALSE"})
        except Exception:
            pass
        self.conectar(load_bubble, "data", bubble, "data")
        self.conectar(load_chi, "data", chi, "data")
        self.conectar(load_chi, "data", export, "data")
        self.finalizar_carregamento_exemplo(load_bubble)
