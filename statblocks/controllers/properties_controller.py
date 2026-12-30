"""
Autor: George Silva Alves
Data: 21/03/2026
Descricao: Controlador do painel de propriedades e das entradas contextuais do BGR.
"""

from __future__ import annotations

import re
import sqlite3

from pathlib import Path

import pandas as pd

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QComboBox, QLineEdit, QWidget

from statblocks.blocks.data.load_csv import LoadCSVNode
from statblocks.blocks.data.load_excel import LoadExcelNode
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
from statblocks.blocks.plots.line_plot import LinePlotNode
from statblocks.blocks.plots.scatter_plot import ScatterPlotNode
from statblocks.blocks.plots.violin_plot import ViolinPlotNode
from statblocks.blocks.stats.chi_square import ChiSquareNode
from statblocks.blocks.stats.linear_regression import LinearRegressionNode
from statblocks.blocks.transform.mutate import MutateNode
from statblocks.blocks.transform.pivot_longer import PivotLongerNode
from statblocks.blocks.transform.select_columns import SelectColumnsNode
from statblocks.ui import SuggestionPropertyComboBox


class PropertiesController:
    """Centraliza sincronizacao do painel de propriedades com contexto de dados."""

    def __init__(self, window) -> None:
        self._window = window
        self._ultimo_no_painel_id: str | None = None

    def _assinatura_contexto_painel(self, node: object) -> tuple[object, ...]:
        """Calcula assinatura simples para evitar reconstrucoes repetidas do painel."""
        w = self._window
        perfil_ctx = w._data_context_service.perfil_colunas_contexto(node)
        numericas: tuple[str, ...] = ()
        categoricas: tuple[str, ...] = ()
        todas: tuple[str, ...] = ()
        if perfil_ctx:
            numericas = tuple(perfil_ctx[0])
            categoricas = tuple(perfil_ctx[1])
            todas = tuple(perfil_ctx[2])
        node_type = w._node_registry_service.tipo_no(node) or ""
        return (
            getattr(node, "id", ""),
            node_type,
            numericas,
            categoricas,
            todas,
            getattr(w, "_ui_language", ""),
        )

    def sincronizar_no_no_painel_propriedades(self, node: object | None) -> None:
        """Carrega o no selecionado no painel de propriedades em clique simples."""
        w = self._window
        if node is None or not hasattr(w, "_prop_widget"):
            return
        node_id = str(getattr(node, "id", "") or "")
        editor_existente = w._prop_widget.get_property_editor_widget(node)
        if node_id and node_id == self._ultimo_no_painel_id and editor_existente is not None:
            self.aplicar_entradas_contextuais_painel(node, force=False)
            return
        try:
            w._prop_widget.setUpdatesEnabled(False)
            w._prop_widget.add_node(node)
        except Exception:
            return
        finally:
            try:
                w._prop_widget.setUpdatesEnabled(True)
            except Exception:
                pass
        editor = w._prop_widget.get_property_editor_widget(node)
        if editor is None:
            return
        self._ultimo_no_painel_id = node_id or None
        self.aplicar_entradas_contextuais_painel(node, force=False)
        editor = w._prop_widget.get_property_editor_widget(node)
        if editor is None:
            return
        try:
            for widget in editor.get_all_property_widgets():
                if isinstance(widget, QComboBox):
                    widget.setMaxVisibleItems(18)
                    widget.setStyleSheet("QComboBox { combobox-popup: 1; }")
                    w._nodegraph_bootstrap_manager.instalar_filtro_combo(widget)
        except Exception:
            return

    def sincronizar_combo_painel_propriedades(self, node: object, prop: str, items: list[str]) -> None:
        """Atualiza os combos do painel de propriedades com a mesma lista do bloco."""
        w = self._window
        if not hasattr(w, "_prop_widget"):
            return
        node_type = w._node_registry_service.tipo_no(node)
        if not node_type:
            return
        valores = [""] + list(items)
        try:
            w.graph.model.set_node_common_properties({node_type: {prop: {"items": valores}}})
        except Exception:
            pass
        editor = w._prop_widget.get_property_editor_widget(node)
        if editor is None:
            return
        widget = editor.get_widget(prop)
        if widget is None or not hasattr(widget, "set_items"):
            return
        try:
            valor_atual = node.get_texto(prop) if hasattr(node, "get_texto") else (node.get_property(prop) or "")
        except Exception:
            valor_atual = ""
        try:
            widget.blockSignals(True)
        except Exception:
            pass
        try:
            widget.set_items(valores)
            if valor_atual in valores:
                idx = widget.findText(valor_atual, Qt.MatchExactly)
                if idx >= 0:
                    widget.setCurrentIndex(idx)
            widget.setMaxVisibleItems(18)
            widget.setStyleSheet("QComboBox { combobox-popup: 1; }")
            w._nodegraph_bootstrap_manager.instalar_filtro_combo(widget)
        except Exception:
            return
        finally:
            try:
                widget.blockSignals(False)
            except Exception:
                pass
        setattr(editor, "_bgr_context_signature", None)

    def listar_arquivos_disponiveis(self, extensoes: tuple[str, ...] | None = None) -> list[str]:
        """Lista arquivos de entrada em `dados_usuario/data` e `data/`."""
        w = self._window
        dados_usuario = getattr(w, "_dados_usuario_dir", w._diretorio_dados_usuario())
        bases = [
            dados_usuario / "data",
            w._diretorio_base_execucao() / "data",
            Path("data"),
        ]
        encontrados: list[str] = []
        vistos: set[str] = set()
        exts = {ext.lower() for ext in (extensoes or ())}
        for base in bases:
            if not base.exists() or not base.is_dir():
                continue
            for arquivo in sorted(base.iterdir()):
                if not arquivo.is_file():
                    continue
                if exts and arquivo.suffix.lower() not in exts:
                    continue
                nome = arquivo.name
                if nome not in vistos:
                    vistos.add(nome)
                    encontrados.append(nome)
        return encontrados

    def extensoes_entrada_para_no(self, node: object) -> tuple[str, ...]:
        """Mapeia um bloco de entrada para extensoes de arquivo sugeridas."""
        if isinstance(node, LoadCSVNode):
            return (".csv",)
        if isinstance(node, LoadTXTNode):
            return (".txt",)
        if isinstance(node, LoadTSVNode):
            return (".tsv",)
        if isinstance(node, (LoadXLSXNode, LoadExcelNode)):
            return (".xlsx", ".xls")
        if isinstance(node, LoadJSONNode):
            return (".json",)
        if isinstance(node, LoadSQLNode):
            return (".db", ".sqlite", ".sqlite3")
        return ()

    def sugestoes_planilhas_excel(self, node: object) -> list[str]:
        """Retorna abas sugeridas para um arquivo XLSX selecionado."""
        w = self._window
        caminho = node.get_texto("file_path") if hasattr(node, "get_texto") else ""
        if not caminho:
            return ["1"]
        path = w._preview_service.resolver_caminho_entrada(caminho)
        if path is None or not path.exists():
            return ["1"]
        try:
            arquivo = pd.ExcelFile(path)
            abas = [str(nome) for nome in arquivo.sheet_names]
            sugestoes = [str(i + 1) for i in range(len(abas))]
            return list(dict.fromkeys(sugestoes + abas))
        except Exception:
            return ["1"]

    def extrair_caminho_sqlite(self, connection_text: str) -> Path | None:
        """Extrai o caminho de banco SQLite de uma string de conexao simples."""
        w = self._window
        match = re.search(r'dbname\s*=\s*["\']([^"\']+)["\']', connection_text or "")
        if not match:
            return None
        return w._preview_service.resolver_caminho_entrada(match.group(1))

    def sugestoes_query_sql(self, node: object) -> list[str]:
        """Gera consultas SQL simples a partir das tabelas do banco selecionado."""
        if not isinstance(node, LoadSQLNode):
            return []
        db_path = self.extrair_caminho_sqlite(node.get_texto("connection"))
        if db_path is None or not db_path.exists():
            return ["SELECT * FROM tabela"]
        try:
            with sqlite3.connect(db_path) as conn:
                tabelas = pd.read_sql_query(
                    "SELECT name FROM sqlite_master WHERE type='table' ORDER BY name",
                    conn,
                )["name"].astype(str).tolist()
        except Exception:
            return ["SELECT * FROM tabela"]
        if not tabelas:
            return ["SELECT * FROM tabela"]
        sugestoes = [f"SELECT * FROM {tabela}" for tabela in tabelas]
        sugestoes.extend([f"SELECT COUNT(*) AS total FROM {tabela}" for tabela in tabelas[:3]])
        return sugestoes

    def sugestoes_formula(self, numericas: list[str], categoricas: list[str], todas: list[str]) -> list[str]:
        """Monta formulas sugeridas para blocos estatisticos."""
        sugestoes: list[str] = []
        if numericas and categoricas:
            sugestoes.append(f"{numericas[0]} ~ {categoricas[0]}")
        if len(numericas) >= 2:
            sugestoes.append(f"{numericas[0]} ~ {numericas[1]}")
        if todas:
            resposta = numericas[0] if numericas else todas[0]
            preditor = categoricas[0] if categoricas else (todas[1] if len(todas) > 1 else todas[0])
            sugestoes.append(f"{resposta} ~ {preditor}")
        return list(dict.fromkeys([s for s in sugestoes if s.strip()]))

    def sugestoes_condicao(self, numericas: list[str], categoricas: list[str]) -> list[str]:
        """Monta filtros comuns para blocos de selecao/filtragem."""
        sugestoes: list[str] = []
        if numericas:
            col = numericas[0]
            sugestoes.extend([f"{col} > 0", f"!is.na({col})", f"{col} >= mean({col}, na.rm=TRUE)"])
        if categoricas:
            col = categoricas[0]
            sugestoes.extend([f'{col} == "A"', f'!is.na({col})', f'{col} %in% c("A", "B")'])
        return list(dict.fromkeys(sugestoes))

    def sugestoes_mutate(self, numericas: list[str], categoricas: list[str]) -> list[str]:
        """Monta expressoes sugeridas para mutate."""
        sugestoes: list[str] = []
        if numericas:
            col = numericas[0]
            sugestoes.append(f"media_{col.lower()} = mean({col}, na.rm=TRUE)")
            sugestoes.append(f"z_{col.lower()} = ({col} - mean({col}, na.rm=TRUE)) / sd({col}, na.rm=TRUE)")
        if len(numericas) >= 2:
            sugestoes.append(f"razao_{numericas[0].lower()} = {numericas[0]} / {numericas[1]}")
        if numericas and categoricas:
            sugestoes.append(
                f'faixa_{numericas[0].lower()} = ifelse({numericas[0]} >= median({numericas[0]}, na.rm=TRUE), "alto", "baixo")'
            )
        return list(dict.fromkeys(sugestoes))

    def sugestoes_bool(self) -> list[str]:
        """Valores booleanos comuns em R."""
        return ["TRUE", "FALSE"]

    def classificar_argumento_auto(self, node: object, prop: str) -> dict[str, object] | None:
        """Infere o tipo de entrada adequado para argumentos de blocos auto-gerados."""
        w = self._window
        info = w._info_no_auto(node)
        if not info:
            return None
        args_norm = [w._node_registry_service.normalizar_categoria(str(arg)) for arg in list(info.get("args", []) or [])]
        func_norm = w._node_registry_service.normalizar_categoria(str(info.get("func", "")))
        perfil_ctx = w._data_context_service.perfil_colunas_contexto(node)
        numericas: list[str] = []
        categoricas: list[str] = []
        todas: list[str] = []
        if perfil_ctx:
            numericas, categoricas, todas = perfil_ctx
        categoria = w._node_registry_service.normalizar_categoria(str(info.get("category", "")))
        prop_norm = w._node_registry_service.normalizar_categoria(prop)

        if prop_norm in {"data", "df", "dataset"}:
            return {"mode": "single", "editable": True, "items": []}
        if prop_norm in {"x", "y", "z", "weights", "size", "value", "values", "response", "predictor", "var", "vars"} and args_norm:
            primeiro_arg = args_norm[0] if args_norm else ""
            if prop_norm == primeiro_arg and perfil_ctx and categoria not in {"graficos", "estatistica"}:
                return {"mode": "single", "editable": False, "items": list(todas)}
        if prop_norm in {"x", "y", "z", "weights", "size", "value", "values", "response", "predictor", "var", "vars"}:
            if categoria == "graficos" and prop_norm == "x":
                return {"mode": "single", "editable": False, "items": list(todas)}
            if categoria == "graficos" and prop_norm in {"y", "weights", "size", "value", "values"}:
                return {"mode": "single", "editable": False, "items": list(numericas or todas)}
            return {"mode": "single", "editable": False, "items": list(todas)}
        if prop_norm in {"col", "column", "columns", "cols", "variables", "features", "measure_vars", "id_vars"}:
            mode = "multi" if prop_norm in {"columns", "cols", "variables", "features", "measure_vars", "id_vars"} else "single"
            return {"mode": mode, "editable": True, "items": list(todas)}
        if prop_norm in {"group", "groups", "class", "classes", "facet", "fill", "colour", "color", "label", "labels"}:
            return {"mode": "single", "editable": False, "items": list(categoricas or todas)}
        if prop_norm in {"formula", "model", "terms"}:
            return {"mode": "single", "editable": True, "items": self.sugestoes_formula(numericas, categoricas, todas)}
        if prop_norm in {"subset", "condition", "filter", "where"}:
            return {"mode": "single", "editable": True, "items": self.sugestoes_condicao(numericas, categoricas)}
        if prop_norm in {"expr", "expression", "transform", "mutate"}:
            return {"mode": "single", "editable": True, "items": self.sugestoes_mutate(numericas, categoricas)}
        if prop_norm in {"method", "type"}:
            if "cor" in func_norm:
                itens = ["pearson", "spearman", "kendall"]
            elif any(token in func_norm for token in ["dist", "cluster", "kmeans"]):
                itens = ["euclidean", "manhattan", "maximum", "canberra"]
            elif "plot" in func_norm:
                itens = ["p", "l", "b", "o", "h", "s"]
            else:
                itens = ["default", "pearson", "euclidean", "manhattan"]
            return {"mode": "single", "editable": True, "items": itens}
        if prop_norm in {"na_rm", "na.rm", "header", "replace", "sort", "decreasing", "plot", "verbose"}:
            return {"mode": "single", "editable": False, "items": self.sugestoes_bool()}
        if prop_norm in {"file", "file_path", "path", "filename"}:
            return {"mode": "single", "editable": True, "items": self.listar_arquivos_disponiveis()}
        if prop_norm in {"con", "connection", "dbname"}:
            bancos = [f'dbname="{nome}"' for nome in self.listar_arquivos_disponiveis((".db", ".sqlite", ".sqlite3"))]
            return {"mode": "single", "editable": True, "items": bancos or ['dbname="dados_usuario/data/minha_base.db"']}
        if prop_norm in {"query", "sql"}:
            return {"mode": "single", "editable": True, "items": self.sugestoes_query_sql(node)}
        if prop_norm in {"sheet", "sheet_name"}:
            return {"mode": "single", "editable": True, "items": self.sugestoes_planilhas_excel(node)}
        if prop_norm in {"url", "sheet_url"}:
            return {"mode": "single", "editable": True, "items": []}
        return None

    def sugestoes_contextuais_propriedade(self, node: object, prop: str) -> dict[str, object] | None:
        """Define sugestoes e tipo de entrada para cada propriedade contextual."""
        w = self._window
        numericas: list[str] = []
        categoricas: list[str] = []
        todas: list[str] = []
        perfil_ctx = w._data_context_service.perfil_colunas_contexto(node)
        if perfil_ctx:
            numericas, categoricas, todas = perfil_ctx

        if prop == "file_path":
            if isinstance(node, (ExportTableCSVNode, ExportTableTXTNode, ExportTablePDFNode)):
                return {
                    "mode": "single",
                    "editable": True,
                    "items": [
                        "dados_usuario/exportacoes/tabela.csv",
                        "dados_usuario/exportacoes/tabela.txt",
                        "dados_usuario/exportacoes/tabela.pdf",
                    ],
                }
            return {
                "mode": "single",
                "editable": True,
                "items": self.listar_arquivos_disponiveis(self.extensoes_entrada_para_no(node)),
            }
        if prop == "sheet":
            return {"mode": "single", "editable": True, "items": self.sugestoes_planilhas_excel(node)}
        if prop in {"header", "flatten"}:
            return {"mode": "single", "editable": False, "items": ["TRUE", "FALSE"]}
        if prop == "sep":
            return {"mode": "single", "editable": True, "items": ['"\\t"', '","', '";"', '"|"', '"\\s+"']}
        if prop == "driver":
            return {
                "mode": "single",
                "editable": True,
                "items": ["RSQLite::SQLite()", "RPostgres::Postgres()", "RMariaDB::MariaDB()", "odbc::odbc()"],
            }
        if prop == "connection":
            bancos = [f'dbname="{nome}"' for nome in self.listar_arquivos_disponiveis((".db", ".sqlite", ".sqlite3"))]
            return {"mode": "single", "editable": True, "items": bancos or ['dbname="dados_usuario/data/minha_base.db"']}
        if prop == "query":
            return {"mode": "single", "editable": True, "items": self.sugestoes_query_sql(node)}
        if prop in {"x", "labels"}:
            itens = categoricas if isinstance(node, (BoxPlotNode, BarChartNode, ViolinPlotNode, ChiSquareNode)) else (numericas if prop == "x" and isinstance(node, (ScatterPlotNode, LinePlotNode, BubblePlotNode, LinearRegressionNode)) else todas)
            if prop == "labels":
                itens = categoricas or todas
            return {"mode": "single", "editable": False, "items": list(itens)}
        if prop == "y":
            itens = categoricas if isinstance(node, ChiSquareNode) else (numericas or todas)
            return {"mode": "single", "editable": False, "items": list(itens)}
        if prop in {"column", "values", "size"}:
            return {"mode": "single", "editable": False, "items": list(numericas or todas)}
        if prop == "group":
            return {"mode": "single", "editable": False, "items": list(categoricas or todas)}
        if prop in {"columns", "by", "id_cols"}:
            return {"mode": "multi", "editable": True, "items": list(todas)}
        if prop in {"names_from", "values_from"}:
            return {"mode": "single", "editable": False, "items": list(todas)}
        if prop in {"names_to", "values_to"}:
            return {"mode": "single", "editable": True, "items": ["variable", "medida", "grupo", "valor", "value", "feature"]}
        if prop == "values_fn":
            return {"mode": "single", "editable": True, "items": ["dplyr::first", "mean", "sum", "median", "max", "min", "length"]}
        if prop == "how":
            return {"mode": "single", "editable": False, "items": ["inner", "left", "right", "full"]}
        if prop == "formula":
            return {"mode": "single", "editable": True, "items": self.sugestoes_formula(numericas, categoricas, todas)}
        if prop == "condition":
            return {"mode": "single", "editable": True, "items": self.sugestoes_condicao(numericas, categoricas)}
        if prop == "expression":
            return {"mode": "single", "editable": True, "items": self.sugestoes_mutate(numericas, categoricas)}
        if prop == "sheet_name":
            return {"mode": "single", "editable": True, "items": ['""', '"Sheet1"', '"Dados"']}
        if prop in {"url", "sheet_url"}:
            return {"mode": "single", "editable": True, "items": []}
        auto_config = self.classificar_argumento_auto(node, prop)
        if auto_config:
            return auto_config
        return None

    def substituir_widget_propriedade(self, editor: object, prop: str, novo_widget: QWidget) -> QWidget:
        """Substitui o widget de uma propriedade no painel mantendo a posicao visual."""
        antigo = editor.get_widget(prop)
        if antigo is None:
            return novo_widget
        container = antigo.parentWidget()
        if container is None or container.layout() is None:
            return antigo
        item_layout = container.layout().itemAt(0)
        if item_layout is None or item_layout.layout() is None:
            return antigo
        grade = item_layout.layout()
        indice = grade.indexOf(antigo)
        if indice < 0:
            return antigo
        row, col, row_span, col_span = grade.getItemPosition(indice)
        tooltip = antigo.toolTip()
        valor_atual = antigo.text() if isinstance(antigo, QLineEdit) else getattr(antigo, "get_value", lambda: "")()
        if hasattr(novo_widget, "set_name"):
            novo_widget.set_name(prop)
        novo_widget.setToolTip(tooltip)
        grade.removeWidget(antigo)
        antigo.hide()
        antigo.deleteLater()
        grade.addWidget(novo_widget, row, col, row_span, col_span)
        widgets_dict = getattr(container, "_PropertiesContainer__property_widgets", None)
        if isinstance(widgets_dict, dict):
            widgets_dict[prop] = novo_widget
        if hasattr(novo_widget, "value_changed"):
            novo_widget.value_changed.connect(editor._on_property_changed)
        if hasattr(novo_widget, "set_value"):
            novo_widget.set_value(valor_atual)
        return novo_widget

    def aplicar_entradas_contextuais_painel(self, node: object, force: bool = False) -> None:
        """Adapta o painel de propriedades para usar seletores contextuais por campo."""
        w = self._window
        if not hasattr(w, "_prop_widget"):
            return
        editor = w._prop_widget.get_property_editor_widget(node)
        if editor is None:
            return
        assinatura = self._assinatura_contexto_painel(node)
        if not force and getattr(editor, "_bgr_context_signature", None) == assinatura:
            return
        try:
            editor.setUpdatesEnabled(False)
        except Exception:
            pass
        widgets = list(editor.get_all_property_widgets())
        try:
            for widget in widgets:
                prop = ""
                if hasattr(widget, "get_name"):
                    try:
                        prop = str(widget.get_name() or "")
                    except Exception:
                        prop = ""
                if not prop or prop == "name":
                    continue
                config = self.sugestoes_contextuais_propriedade(node, prop)
                if not config:
                    continue
                items = [str(item) for item in config.get("items", []) if str(item).strip()]
                mode = str(config.get("mode", "single"))
                editable = bool(config.get("editable", True))
                if isinstance(widget, QComboBox) and not isinstance(widget, SuggestionPropertyComboBox):
                    try:
                        widget.blockSignals(True)
                        widget.clear()
                        widget.addItems([""] + items)
                        widget.setEditable(editable)
                        widget.setMaxVisibleItems(18)
                        widget.setStyleSheet("QComboBox { combobox-popup: 1; }")
                        w._nodegraph_bootstrap_manager.instalar_filtro_combo(widget)
                    finally:
                        widget.blockSignals(False)
                    continue
                if not isinstance(widget, SuggestionPropertyComboBox):
                    novo_widget = SuggestionPropertyComboBox(append_mode=(mode == "multi"))
                    novo_widget = self.substituir_widget_propriedade(editor, prop, novo_widget)
                    widget = novo_widget
                widget.set_append_mode(mode == "multi")
                widget.setEditable(editable)
                widget.set_items([""] + items)
                w._nodegraph_bootstrap_manager.instalar_filtro_combo(widget)
            setattr(editor, "_bgr_context_signature", assinatura)
        finally:
            try:
                editor.setUpdatesEnabled(True)
            except Exception:
                pass

    def elevar_popup_combo(self, combo: QComboBox) -> None:
        """Forca o popup do combo a aparecer acima dos demais widgets do no."""
        try:
            view = combo.view()
            if view is None:
                return
            popup = view.window()
            popup.raise_()
            popup.activateWindow()
        except Exception:
            return

    def on_property_changed(self, node, prop_name: str, value: object) -> None:
        """Reage a alteracoes de propriedades dos nos."""
        w = self._window
        if w._edit_locked and prop_name == "pos":
            node_id = getattr(node, "id", "")
            pos = w._locked_positions.get(node_id)
            if pos is not None:
                try:
                    node.set_property("pos", pos, push_undo=False)
                except Exception:
                    pass
            return
        w._run_state = "inactive"
        w._set_active(False)
        w._execution_artifact_service.invalidar_mapas_ativos()
        if hasattr(w, "_preview_view"):
            w._preview_view.set_message(w._tr("pending_changes"))
        if getattr(node, "IS_TABLE_INPUT", False) and prop_name in {
            "file_path",
            "sep",
            "sheet",
            "flatten",
            "connection",
            "query",
            "sheet_url",
            "sheet_name",
            "url",
        }:
            w._preview_service.invalidar_cache_dataframes()
            w._data_context_service.invalidar_perfis()
            w._preview_service.carregar_tabela_preview(node)
            w._data_context_service.atualizar_combos_para_todos()
        if (
            isinstance(node, SelectColumnsNode)
            and prop_name == "columns"
        ) or (
            isinstance(node, MutateNode)
            and prop_name == "expression"
        ) or (
            isinstance(node, PivotLongerNode)
            and prop_name in {"columns", "names_to", "values_to"}
        ):
            w._data_context_service.atualizar_combos_para_todos()
