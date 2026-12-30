"""
Autor: George Silva Alves
Data: 21/03/2026
Descricao: Servico de previews, tabelas e sincronizacao do painel de resultados do BGR.
"""

from __future__ import annotations

import csv
import ast
import io
import re
import sqlite3
from contextlib import closing
from urllib.parse import parse_qs, quote, urlparse
from urllib.request import urlopen
from pathlib import Path

import networkx as nx
import pandas as pd
from PySide6.QtGui import QPixmap
from PySide6.QtWidgets import QTableWidgetItem

from statblocks.blocks.data.load_api import LoadAPINode
from statblocks.blocks.data.load_csv import LoadCSVNode
from statblocks.blocks.data.load_json import LoadJSONNode
from statblocks.blocks.data.load_google_sheets import LoadGoogleSheetsNode
from statblocks.blocks.data.load_sql import LoadSQLNode
from statblocks.blocks.data.load_tsv import LoadTSVNode
from statblocks.blocks.data.load_txt import LoadTXTNode
from statblocks.blocks.data.load_xlsx import LoadXLSXNode


class PreviewService:
    """Centraliza preview de entradas, artefatos e sincronizacao do painel inferior."""

    def __init__(self, window) -> None:
        self._window = window

    def invalidar_cache_dataframes(self) -> None:
        """Limpa o cache de dataframes de preview da sessao atual."""
        self._window._preview_df_cache.clear()

    def mostrar_tabela_input(self, nodes: list[object]) -> None:
        """Exibe a tabela do primeiro no de entrada encontrado."""
        for node in nodes:
            if getattr(node, "IS_TABLE_INPUT", False):
                self.carregar_tabela_preview(node)
                return

    def preencher_tabela(self, path: Path, delimiter: str) -> None:
        """Preenche a tabela a partir de um arquivo delimitado."""
        w = self._window
        if not hasattr(w, "_table_view"):
            return
        with path.open("r", encoding="utf-8", errors="ignore", newline="") as f:
            reader = csv.reader(f, delimiter=delimiter)
            linhas = []
            for idx, row in enumerate(reader):
                if idx >= 500:
                    break
                linhas.append(row)
        if not linhas:
            return
        headers = linhas[0]
        data_rows = linhas[1:]
        w._table_view.setColumnCount(len(headers))
        w._table_view.setRowCount(len(data_rows))
        w._table_view.setHorizontalHeaderLabels(headers)
        for r_idx, row in enumerate(data_rows):
            for c_idx, value in enumerate(row):
                w._table_view.setItem(r_idx, c_idx, QTableWidgetItem(str(value)))
        if hasattr(w, "_results_context_label"):
            w._results_context_label.setText(
                w._tr("context_derived_table", name=path.name, rows=len(data_rows))
            )

    def preencher_tabela_df(self, df: pd.DataFrame) -> None:
        """Preenche a tabela de resultados a partir de um DataFrame."""
        w = self._window
        if not hasattr(w, "_table_view"):
            return
        if df is None or df.empty:
            w._table_view.setRowCount(0)
            w._table_view.setColumnCount(0)
            w._table_view.setHorizontalHeaderLabels([])
            return
        total_rows = len(df)
        limite_preview = 500
        df_exibicao = df if total_rows <= limite_preview else df.head(limite_preview)
        headers = [str(c) for c in df_exibicao.columns]
        w._table_view.setColumnCount(len(headers))
        w._table_view.setRowCount(len(df_exibicao))
        w._table_view.setHorizontalHeaderLabels(headers)
        for r_idx, (_, row) in enumerate(df_exibicao.iterrows()):
            for c_idx, value in enumerate(row):
                w._table_view.setItem(r_idx, c_idx, QTableWidgetItem(str(value)))
        if hasattr(w, "_results_context_label"):
            if total_rows > len(df_exibicao):
                w._results_context_label.setText(
                    w._tr("context_input_table_truncated", shown=len(df_exibicao), total=total_rows)
                )
            else:
                w._results_context_label.setText(w._tr("context_input_table", rows=total_rows))

    def resolver_caminho_entrada(self, caminho: str) -> Path | None:
        """Resolve caminhos informados pelo usuario usando `dados_usuario/data` e `data`."""
        w = self._window
        texto = (caminho or "").strip()
        if not texto or "://" in texto:
            return None
        path = Path(texto)
        if path.is_absolute():
            return path
        base_exec = w._diretorio_base_execucao()
        dados_usuario = getattr(w, "_dados_usuario_dir", w._diretorio_dados_usuario())
        if "/" not in texto and "\\" not in texto:
            for candidato in [dados_usuario / "data" / texto, base_exec / "data" / texto, Path("data") / texto]:
                if candidato.exists():
                    return candidato
        candidato_exec_relativo = base_exec / path
        if candidato_exec_relativo.exists():
            return candidato_exec_relativo
        return Path.cwd() / path

    def normalizar_separador_texto(self, separador: str) -> str:
        """Converte separadores escapados digitados pelo usuario em texto real."""
        texto = (separador or "").strip("\"'")
        if not texto:
            return "\t"
        mapa = {r"\t": "\t", r"\n": "\n", r"\r": "\r", r"\s+": r"\s+"}
        return mapa.get(texto, texto)

    def resolver_sheet_excel_preview(self, sheet_text: str) -> int | str:
        """Converte o indice humano 1-based para o padrao do pandas no preview."""
        texto = (sheet_text or "1").strip().strip("\"'")
        if not texto:
            return 0
        try:
            indice_humano = int(texto)
        except ValueError:
            return texto
        return max(0, indice_humano - 1)

    def ler_dataframe_preview(self, node: object, max_rows: int = 500) -> pd.DataFrame | None:
        """Le um DataFrame de preview a partir de um bloco de entrada."""
        w = self._window
        caminho = node.get_texto("file_path") if hasattr(node, "get_texto") else ""
        params_cache = [str(max_rows)]
        path: Path | None = None

        if isinstance(node, LoadSQLNode):
            connection = node.get_texto("connection") or ""
            query = node.get_texto("query") or ""
            match = re.search(r'dbname\s*=\s*["\']([^"\']+)["\']', connection)
            if not match or not query:
                return None
            path = self.resolver_caminho_entrada(match.group(1))
            if path is None or not path.exists():
                return None
            params_cache.extend([str(path.resolve()), connection, query])
        elif isinstance(node, LoadGoogleSheetsNode):
            sheet_url = node.get_texto("sheet_url") or ""
            if not sheet_url:
                return None
            csv_url = self._google_sheets_csv_url(
                sheet_url,
                node.get_texto("sheet_name") or "",
            )
            if not csv_url:
                return None
            params_cache.append(csv_url)
        elif isinstance(node, LoadAPINode):
            caminho = node.get_texto("url") or ""
            if not caminho:
                return None
            params_cache.extend([caminho, node.get_texto("flatten") or "TRUE"])
            if "://" not in caminho:
                path = self.resolver_caminho_entrada(caminho)
                if path is None or not path.exists():
                    return None
                params_cache.append(str(path.resolve()))
        else:
            if not caminho:
                return None
            path = self.resolver_caminho_entrada(caminho)
            if path is None or not path.exists():
                return None
            params_cache.append(str(path.resolve()))
            if isinstance(node, LoadTXTNode):
                params_cache.append(node.get_texto("sep") or "")
            elif isinstance(node, LoadXLSXNode):
                params_cache.append(node.get_texto("sheet") or "")
            elif isinstance(node, LoadJSONNode):
                params_cache.append(node.get_texto("flatten") or "")

        cache_key = f"{node.__class__.__name__}|{'|'.join(params_cache)}"
        cached_df = w._preview_df_cache.get(cache_key)
        if cached_df is not None:
            return cached_df.copy()

        try:
            if isinstance(node, LoadSQLNode):
                connection = node.get_texto("connection") or ""
                query = node.get_texto("query") or ""
                query = self._consulta_sql_preview(query)
                with closing(sqlite3.connect(path)) as conn:
                    df = pd.read_sql_query(query, conn).head(max_rows)
            elif isinstance(node, LoadGoogleSheetsNode):
                csv_url = self._google_sheets_csv_url(
                    node.get_texto("sheet_url") or "",
                    node.get_texto("sheet_name") or "",
                )
                with urlopen(csv_url, timeout=10) as response:
                    payload = response.read(5 * 1024 * 1024 + 1)
                if len(payload) > 5 * 1024 * 1024 or payload.lstrip().startswith(b"<"):
                    return None
                df = pd.read_csv(io.BytesIO(payload), nrows=max_rows).dropna(axis=1, how="all")
            elif isinstance(node, LoadAPINode):
                url = node.get_texto("url") or ""
                if "://" in url:
                    with urlopen(url, timeout=10) as response:
                        payload = response.read(5 * 1024 * 1024 + 1)
                    if len(payload) > 5 * 1024 * 1024:
                        return None
                    source = io.BytesIO(payload)
                else:
                    source = self.resolver_caminho_entrada(url)
                    if source is None or not source.exists():
                        return None
                try:
                    df = pd.read_json(source).head(max_rows)
                except ValueError:
                    if isinstance(source, io.BytesIO):
                        source.seek(0)
                    df = pd.read_json(source, lines=True).head(max_rows)
            elif isinstance(node, LoadCSVNode):
                df = pd.read_csv(path, sep=",", nrows=max_rows, encoding_errors="ignore")
            elif isinstance(node, LoadTSVNode):
                df = pd.read_csv(path, sep="\t", nrows=max_rows, encoding_errors="ignore")
            elif isinstance(node, LoadTXTNode):
                sep = self.normalizar_separador_texto(node.get_texto("sep") or "\t")
                kwargs = {"sep": sep, "nrows": max_rows, "encoding_errors": "ignore"}
                if len(sep) > 1:
                    kwargs["engine"] = "python"
                df = pd.read_csv(path, **kwargs)
            elif isinstance(node, LoadXLSXNode):
                sheet_value = self.resolver_sheet_excel_preview(node.get_texto("sheet"))
                dataframe = pd.read_excel(path, sheet_name=sheet_value)
                if isinstance(dataframe, dict):
                    primeira_aba = next(iter(dataframe.values()), None)
                    if primeira_aba is None:
                        return None
                    df = primeira_aba.head(max_rows)
                else:
                    df = dataframe.head(max_rows)
            elif isinstance(node, LoadJSONNode):
                try:
                    df = pd.read_json(path).head(max_rows)
                except ValueError:
                    df = pd.read_json(path, lines=True).head(max_rows)
            else:
                return None
        except Exception:
            return None
        w._preview_df_cache[cache_key] = df.copy()
        return df

    @staticmethod
    def _consulta_sql_preview(query: str) -> str:
        """Converte uma expressao de string R em SQL para a previa Python."""
        texto = (query or "").strip()
        if len(texto) >= 2 and texto[0] in "\"'" and texto[-1] == texto[0]:
            try:
                valor = ast.literal_eval(texto)
                if isinstance(valor, str):
                    return valor
            except (SyntaxError, ValueError):
                return texto[1:-1]
        return texto

    @staticmethod
    def _google_sheets_csv_url(sheet_url: str, sheet_name: str = "") -> str | None:
        """Monta a URL CSV sem autenticacao para uma planilha Google publica."""
        texto_url = (sheet_url or "").strip()
        parsed = urlparse(texto_url if "://" in texto_url else "")
        match = re.search(r"/spreadsheets/d/([^/?#]+)", parsed.path)
        sheet_id = match.group(1) if match else texto_url
        if not re.fullmatch(r"[A-Za-z0-9_-]{10,}", sheet_id):
            return None

        fragment = parse_qs(parsed.fragment)
        query = parse_qs(parsed.query)
        gid = next(iter(query.get("gid", [])), None) or next(
            iter(fragment.get("gid", [])), None
        )
        nome_aba = (sheet_name or "").strip()
        if nome_aba:
            try:
                valor = ast.literal_eval(nome_aba)
                if isinstance(valor, str):
                    nome_aba = valor.strip()
            except (SyntaxError, ValueError):
                nome_aba = nome_aba.strip("\"'")

        base = f"https://docs.google.com/spreadsheets/d/{sheet_id}"
        if gid:
            return f"{base}/export?format=csv&gid={quote(gid, safe='')}"
        if nome_aba and not nome_aba.isdigit():
            return f"{base}/gviz/tq?tqx=out:csv&sheet={quote(nome_aba, safe='')}"
        return f"{base}/export?format=csv"

    def carregar_tabela_preview(self, node: object) -> None:
        """Carrega uma previa simples de tabela na aba de resultados."""
        w = self._window
        if not hasattr(w, "_table_view"):
            return
        df = self.ler_dataframe_preview(node)
        if df is None:
            w._table_view.setRowCount(0)
            w._table_view.setColumnCount(0)
            w._table_view.setHorizontalHeaderLabels([])
            return
        self.preencher_tabela_df(df)
        if hasattr(w, "_bottom_tabs"):
            w._bottom_tabs.setCurrentIndex(w._tab_index_tabelas)

    def carregar_grade_teste(self) -> None:
        """Carrega uma base simples de exemplo na aba de resultados."""
        path = Path("data") / "botany_iris.csv"
        if path.exists():
            self.preencher_tabela(path, ",")

    def gerar_preview_png(self, nodes: list[object]) -> None:
        """Gera previas de PNG, CSV e TXT para os blocos relevantes do fluxo."""
        w = self._window
        script_preview, erros, plot_map, table_map, stats_map = self.gerar_script_previews(nodes)
        if erros:
            w._results_controller.mostrar_erros_pipeline(erros)
            return
        script_preview = w._r_runtime_service.injetar_libraries_automaticas(script_preview, nodes)
        script_preview = w._formatar_script_r(script_preview)
        cache_key = w._execution_artifact_service.hash_script("preview", script_preview)
        script_path = Path("output") / "pipeline_preview.R"
        w._pipeline.salvar_script(script_path, script_preview)

        def _after_preview() -> None:
            w._plot_output_map = plot_map
            w._table_output_map = table_map
            w._stats_output_map = stats_map
            w._execution_artifact_service.salvar_cache_execucao(
                cache_key, plot_map, table_map, stats_map
            )
            w._set_active(True)
            w._apply_pipeline_visual_state("active")
            self.sincronizar_preview_com_selecao()

        if w._execution_artifact_service.reusar_cache_execucao(
            cache_key, script_preview, _after_preview
        ):
            return
        w._r_runtime_service.start_r_process(script_path, _after_preview, clear_log=False)

    def render_plot_for_node(self, node: object, allow_run: bool = False) -> None:
        """Mostra ou gera o grafico de um bloco selecionado."""
        w = self._window
        topo = w._pipeline_topology_service
        if w._is_active and not allow_run:
            self.mostrar_plot_do_no(node)
            return
        if not allow_run:
            return
        if w._r_running:
            w._pending_render_node = node
            w._pending_render_kind = "plot"
            return
        erros = w._pipeline_validation_service.validate_plot_node(node)
        if erros:
            w._results_controller.mostrar_erros_pipeline(erros)
            return
        nodes = topo.coletar_nos_conectados()
        if not nodes:
            return
        w._r_running = True
        dag, _ = topo.build_dag(nodes)
        if node not in dag:
            return
        sub_nodes = list(nx.ancestors(dag, node)) + [node]
        script_png, erros = w._pipeline.gerar_script(sub_nodes, plot_device="png")
        if erros:
            w._results_controller.mostrar_erros_pipeline(erros)
            return
        script_png = w._r_runtime_service.injetar_libraries_automaticas(script_png, sub_nodes)
        script_png = w._formatar_script_r(script_png)
        script_path = Path("output") / "pipeline_preview.R"
        w._pipeline.salvar_script(script_path, script_png)

        def _after_png() -> None:
            imagem = Path("output") / "output.png"
            if imagem.exists():
                self.atualizar_preview(imagem)
                if hasattr(w, "_bottom_tabs"):
                    w._bottom_tabs.setCurrentIndex(1)

        w._r_runtime_service.start_r_process(script_path, _after_png, clear_log=False)

    def render_table_for_node(self, node: object, allow_run: bool = False) -> None:
        """Renderiza a tabela de saida do bloco selecionado."""
        w = self._window
        topo = w._pipeline_topology_service
        if w._is_active and not allow_run:
            self.mostrar_tabela_do_no(node)
            return
        if not allow_run:
            return
        if w._r_running:
            w._pending_render_node = node
            w._pending_render_kind = "table"
            return
        nodes = topo.coletar_nos_conectados()
        if not nodes:
            return
        dag, _ = topo.build_dag(nodes)
        if node not in dag:
            return
        sub_nodes = list(nx.ancestors(dag, node)) + [node]
        script, erros = w._pipeline.gerar_script(sub_nodes, plot_device="pdf")
        if erros:
            w._results_controller.mostrar_erros_pipeline(erros)
            return
        script = w._r_runtime_service.injetar_libraries_automaticas(script, sub_nodes)
        script = w._formatar_script_r(script)
        ordem = list(nx.topological_sort(dag.subgraph(sub_nodes)))
        output_vars = w._r_script_builder_service.assign_output_variables(ordem)
        out_var = w._r_script_builder_service.preferred_output(node, output_vars)
        if not out_var:
            return
        script += "\n\n" + w._r_script_builder_service.write_csv_safe_snippet(
            out_var,
            Path("output") / "preview_table.csv",
            "preview_table",
        )
        script_path = Path("output") / "preview_table.R"
        w._pipeline.salvar_script(script_path, script)
        w.script_view.setPlainText(script)
        w._r_running = True

        def _after_table() -> None:
            table_path = Path("output") / "preview_table.csv"
            if table_path.exists():
                self.preencher_tabela(table_path, ",")
                if hasattr(w, "_bottom_tabs"):
                    w._bottom_tabs.setCurrentIndex(w._tab_index_tabelas)

        w._r_runtime_service.start_r_process(script_path, _after_table, clear_log=False)

    def render_stats_for_node(self, node: object) -> None:
        """Executa estatistica e mostra resultados no console da aplicacao."""
        w = self._window
        topo = w._pipeline_topology_service
        if w._r_running:
            w._pending_render_node = node
            w._pending_render_kind = "stats"
            return
        nodes = topo.coletar_nos_conectados()
        if not nodes:
            return
        dag, _ = topo.build_dag(nodes)
        if node not in dag:
            return
        sub_nodes = list(nx.ancestors(dag, node)) + [node]
        script, erros = w._pipeline.gerar_script(sub_nodes, plot_device="pdf")
        if erros:
            w._results_controller.mostrar_erros_pipeline(erros)
            return
        script = w._r_runtime_service.injetar_libraries_automaticas(script, sub_nodes)
        script = w._formatar_script_r(script)
        ordem = list(nx.topological_sort(dag.subgraph(sub_nodes)))
        output_vars = w._r_script_builder_service.assign_output_variables(ordem)
        out_var = w._r_script_builder_service.preferred_output(node, output_vars)
        if out_var:
            script += f"\n\nprint({out_var})"
        script_path = Path("output") / "preview_stats.R"
        w._pipeline.salvar_script(script_path, script)
        w.script_view.setPlainText(script)
        w._r_running = True

        def _after_stats() -> None:
            if hasattr(w, "_bottom_tabs"):
                w._bottom_tabs.setCurrentIndex(w._tab_index_logs)

        w._r_runtime_service.start_r_process(script_path, _after_stats, clear_log=False)

    def gerar_script_previews(self, nodes: list[object]):
        """Gera script R com artefatos de preview para graficos, tabelas e estatisticas."""
        w = self._window
        errors = []
        builder = w._r_script_builder_service
        edges = builder.collect_detailed_edges(nodes)
        dag = nx.DiGraph()
        dag.add_nodes_from(nodes)
        for src, dst, _, _ in edges:
            dag.add_edge(src, dst)
        try:
            ordem = list(nx.topological_sort(dag))
        except nx.NetworkXUnfeasible:
            return "", ["Ciclo detectado no pipeline."], {}, {}, {}
        output_vars = builder.assign_output_variables(ordem)
        linhas = []
        plot_map = {}
        table_map = {}
        stats_map = {}
        plot_dir = Path("output") / "plots"
        table_dir = Path("output") / "tables"
        stats_dir = Path("output") / "stats"
        plot_dir.mkdir(parents=True, exist_ok=True)
        table_dir.mkdir(parents=True, exist_ok=True)
        stats_dir.mkdir(parents=True, exist_ok=True)

        for idx, node in enumerate(ordem, start=1):
            inputs = builder.resolve_detailed_inputs(node, edges, output_vars)
            outputs = output_vars.get(node, {})
            try:
                codigo = node.generate_r_code(inputs, outputs)
            except AttributeError:
                errors.append("Bloco sem metodo generate_r_code.")
                continue
            except ValueError as exc:
                errors.append(str(exc))
                continue
            if codigo:
                codigo = codigo.strip()
                linhas.append(builder.preview_step_comment(node, idx, outputs))
                if w._node_registry_service.tem_papel(node, "plot", auto_node_info=w._auto_node_info):
                    out_png = plot_dir / f"{idx:02d}_{builder.node_slug(node)}.png"
                    linhas.append(w._execution_artifact_service.r_png_device_cmd(out_png))
                    linhas.append(codigo)
                    linhas.append("invisible(grDevices::dev.off())")
                    plot_map[node.id] = out_png
                else:
                    linhas.append(codigo)
            if w._node_registry_service.tem_papel(node, "table", auto_node_info=w._auto_node_info):
                out_var = builder.preferred_output(node, output_vars)
                if out_var:
                    node_slug = builder.node_slug(node)
                    out_csv = table_dir / f"{idx:02d}_{node_slug}.csv"
                    linhas.append(builder.write_csv_safe_snippet(out_var, out_csv, node_slug))
                    table_map[node.id] = out_csv
            if w._node_registry_service.tem_papel(node, "stats", auto_node_info=w._auto_node_info):
                out_var = builder.preferred_output(node, output_vars)
                if out_var:
                    out_txt = stats_dir / f"{idx:02d}_{builder.node_slug(node)}.txt"
                    linhas.append(
                        builder.write_stats_output_snippet(
                            out_var,
                            out_txt,
                            w._node_presentation_service.nome_exibicao_no(node),
                        )
                    )
                    stats_map[node.id] = out_txt
        if errors:
            return "", errors, {}, {}, {}
        script = w._formatar_script_r("\n\n".join(linhas))
        return script, [], plot_map, table_map, stats_map

    def mostrar_plot_do_no(self, node: object) -> bool:
        """Mostra o PNG gerado para o bloco selecionado."""
        w = self._window
        path = w._plot_output_map.get(getattr(node, "id", ""))
        if path and Path(path).exists():
            self.atualizar_preview(Path(path))
            if hasattr(w, "_results_context_label"):
                w._results_context_label.setText(
                    w._tr(
                        "context_plot",
                        node=w._node_presentation_service.nome_exibicao_no(node),
                        file=Path(path).name,
                    )
                )
            if hasattr(w, "_bottom_tabs"):
                w._bottom_tabs.setCurrentIndex(w._tab_index_graficos)
            return True
        if hasattr(w, "_preview_view"):
            w._preview_view.set_message(w._tr("running_pipeline_until", target=w._node_presentation_service.nome_exibicao_no(node)))
        self.render_plot_for_node(node, allow_run=True)
        return False

    def mostrar_tabela_do_no(self, node: object) -> bool:
        """Mostra a tabela gerada para o bloco selecionado."""
        w = self._window
        path = w._table_output_map.get(getattr(node, "id", ""))
        if path and Path(path).exists():
            self.preencher_tabela(Path(path), ",")
            if hasattr(w, "_results_context_label"):
                w._results_context_label.setText(
                    w._tr(
                        "context_output",
                        node=w._node_presentation_service.nome_exibicao_no(node),
                        file=Path(path).name,
                    )
                )
            if hasattr(w, "_bottom_tabs"):
                w._bottom_tabs.setCurrentIndex(w._tab_index_tabelas)
            return True
        if getattr(node, "IS_TABLE_INPUT", False):
            self.carregar_tabela_preview(node)
            if hasattr(w, "_results_context_label"):
                w._results_context_label.setText(
                    w._tr(
                        "context_original_input",
                        node=w._node_presentation_service.nome_exibicao_no(node),
                    )
                )
            return True
        if hasattr(w, "_table_view"):
            w._table_view.setRowCount(0)
            w._table_view.setColumnCount(0)
            w._table_view.setHorizontalHeaderLabels([])
        return False

    def mostrar_stats_do_no(self, node: object) -> bool:
        """Mostra a saida estatistica gerada para o bloco selecionado."""
        w = self._window
        path = w._stats_output_map.get(getattr(node, "id", ""))
        if path and Path(path).exists():
            try:
                texto = Path(path).read_text(encoding="utf-8", errors="ignore").strip()
            except Exception:
                texto = ""
            if hasattr(w, "_log_view"):
                w._log_view.setPlainText(texto or w._tr("stats_no_output_for_block"))
            if hasattr(w, "_results_context_label"):
                w._results_context_label.setText(
                    w._tr(
                        "context_stats",
                        node=w._node_presentation_service.nome_exibicao_no(node),
                        file=Path(path).name,
                    )
                )
            if hasattr(w, "_bottom_tabs"):
                w._bottom_tabs.setCurrentIndex(w._tab_index_logs)
            return True
        if hasattr(w, "_bottom_tabs"):
            w._bottom_tabs.setCurrentIndex(w._tab_index_logs)
        if hasattr(w, "_log_view"):
            w._log_view.setPlainText(
                w._tr(
                    "running_pipeline_until",
                    target=w._node_presentation_service.nome_exibicao_no(node),
                )
            )
        self.render_stats_for_node(node)
        return False

    def possui_artefato_contexto(self, node: object, mapa: dict[str, Path]) -> bool:
        """Indica se um no possui artefato salvo para a aba correspondente."""
        path = mapa.get(getattr(node, "id", ""))
        return bool(path and Path(path).exists())

    def sincronizar_contexto_do_no(self, node: object) -> None:
        """Mostra tabela, grafico ou terminal conforme o tipo do no selecionado."""
        w = self._window
        if node is None:
            return
        if w._node_registry_service.tem_papel(node, "plot", auto_node_info=w._auto_node_info) or self.possui_artefato_contexto(node, w._plot_output_map):
            self.mostrar_plot_do_no(node)
            return
        if w._node_registry_service.tem_papel(node, "stats", auto_node_info=w._auto_node_info) or self.possui_artefato_contexto(node, w._stats_output_map):
            self.mostrar_stats_do_no(node)
            return
        if w._node_registry_service.tem_papel(node, "table", auto_node_info=w._auto_node_info) or self.possui_artefato_contexto(node, w._table_output_map):
            self.mostrar_tabela_do_no(node)
            return
        if self.mostrar_tabela_do_no(node):
            return
        if self.mostrar_stats_do_no(node):
            return
        self.mostrar_plot_do_no(node)

    def sincronizar_preview_com_selecao(self, selected_node: object | None = None) -> None:
        """Sincroniza as abas inferiores com o bloco selecionado."""
        w = self._window
        if selected_node is not None:
            self.sincronizar_contexto_do_no(selected_node)
            return
        selecionados = w.graph.selected_nodes()
        if selecionados:
            self.sincronizar_contexto_do_no(selecionados[0])
            return
        for mapa in (w._plot_output_map, w._table_output_map, w._stats_output_map):
            if not mapa:
                continue
            node_id = next(iter(mapa.keys()))
            for node in w.graph.all_nodes():
                if getattr(node, "id", "") == node_id:
                    self.sincronizar_contexto_do_no(node)
                    return

    def atualizar_preview(self, imagem_path: Path) -> None:
        """Carrega uma imagem gerada e mostra no preview."""
        w = self._window
        pixmap = QPixmap(str(imagem_path))
        if pixmap.isNull():
            if hasattr(w, "_preview_view"):
                w._preview_view.set_message(w._tr("image_load_fail"))
            return
        if hasattr(w, "_preview_view"):
            w._preview_view.set_pixmap(pixmap)
