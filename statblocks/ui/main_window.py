"""
Autor: George Silva Alves
Data: 14/03/2026
Descricao: Versao final do BGR - Block Graphic R para apresentacao de IC/TCC.
"""

from __future__ import annotations

# Importacoes basicas do sistema.
import os
import sys
import shutil
import re
import sqlite3
import zipfile
import tempfile
import time
import traceback
from datetime import datetime
from pathlib import Path
import pandas as pd

# Import opcional para pausar/retomar processo do R.
try:
    import psutil  # type: ignore
except Exception:
    psutil = None

# Garante que o projeto esteja no sys.path quando executado direto.
ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
# Ajuste de compatibilidade para o NodeGraphQt no Python 3.13+.
from statblocks.compat import ensure_distutils
from statblocks.application_context import ApplicationContext

ensure_distutils()

# Importacoes do Qt.
from PySide6.QtCore import (
    Qt,
    QProcess,
    QUrl,
    QObject,
    QThread,
)
from PySide6.QtGui import QDesktopServices, QIcon
from PySide6.QtWidgets import (
    QApplication,
    QCompleter,
    QMainWindow,
    QMessageBox,
    QComboBox,
    QVBoxLayout,
    QWidget,
)

# Importacoes do NodeGraphQt.
from NodeGraphQt import NodeGraph

# Importa gerador automatico e pipeline.
from statblocks.execution.r_runner import detectar_backend_r
from statblocks.i18n import translate
from statblocks.services import (
    diretorio_base_execucao_global,
    registrar_falha_fatal,
    registrar_trilha_startup,
)
from statblocks.ui import (
    ManualWindow,
)

class StatBlocksMainWindow(QMainWindow):
    """Janela principal do BGR."""

    def __init__(self) -> None:
        super().__init__()
        registrar_trilha_startup("Inicio de StatBlocksMainWindow.__init__")
        self.setWindowTitle("BGR - Block Graphic R")
        self.setWindowIcon(QIcon(str(ROOT / "statblocks" / "assets" / "app_icon.png")))
        self.resize(1280, 800)

        # Instancia o grafo visual.
        self.graph = NodeGraph()

        self._ui_language = "pt-BR"
        self._didactic_mode = "hibrido"
        self._theme_mode = "claro"
        self._app_context = ApplicationContext(
            self,
            project_root=ROOT,
            base_dir=diretorio_base_execucao_global(),
        )
        self._app_context.bind_to_window()
        self._node_registry_service.registrar_blocos_manuais()

        # Cache de pacotes auto-gerados para exibir na sidebar.
        self._auto_functions_map: dict[str, list[dict]] = {}
        self._auto_loaded_packages: set[str] = set()
        self._auto_class_cache: dict[str, dict[str, type]] = {}
        self._auto_registered_types: set[str] = set()
        # Mapa de dicas detalhadas por tipo de bloco.
        self._node_help_map: dict[str, str] = {}
        # Processo R em execucao (run/pause/stop).
        self._r_process: QProcess | None = None
        self._r_running = False
        self._r_output_buffer: list[str] = []
        self._r_error_buffer: list[str] = []
        self._pending_render_node = None
        self._pending_render_kind: str | None = None
        self._manual_window: ManualWindow | None = None
        self._r_help_cache: dict[str, str] = {}
        self._help_request_key = ""
        self._help_running_key = ""
        self._dados_usuario_dir = self._garantir_diretorio_dados_usuario()
        self._help_last_failed_key = ""
        self._help_request_context: dict[str, object] = {}
        self._help_thread: QThread | None = None
        self._help_worker: QObject | None = None
        self._package_sync_thread: QThread | None = None
        self._package_sync_worker: QObject | None = None
        self._pending_package_sync_force = False
        self._auto_node_info: dict[str, dict[str, str]] = {}
        self._table_profiles: dict[str, dict] = {}
        self._preview_df_cache: dict[str, pd.DataFrame] = {}
        self._is_active = False
        self._plot_output_map: dict[str, Path] = {}
        self._table_output_map: dict[str, Path] = {}
        self._stats_output_map: dict[str, Path] = {}
        self._run_state = "inactive"
        self._paused = False
        self._status_icons: dict[str, Path] = {}
        self._category_collapsed: dict[str, bool] = {}
        self._category_icons: dict[str, QIcon] = {}
        self._search_completer: QCompleter | None = None
        self._installed_packages: list[str] = []
        self._installed_packages_set: set[str] = set()
        self._r_backend = detectar_backend_r("auto")
        self._last_package_sync_ts = 0.0
        self._edit_locked = False
        self._locked_positions: dict[str, list[float]] = {}
        self._execution_cache: dict[str, dict[str, object]] = {}
        self._startup_auto_packages_enabled = False
        self._results_panel_maximized = False
        self._execution_artifact_service.carregar_cache_execucao_disco()

        # Central com o canvas do NodeGraphQt.
        central = QWidget()
        central_layout = QVBoxLayout(central)
        central_layout.setContentsMargins(0, 0, 0, 0)
        central_layout.setSpacing(0)
        central_layout.addWidget(self.graph.widget, 1)
        self.setCentralWidget(central)
        self._nodegraph_bootstrap_manager.configure()

        # Docks e paines.
        self._init_sidebar()
        self._init_bottom_panel()
        self._preview_service.carregar_grade_teste()
        self._init_properties_panel()
        self._init_help_panel()
        self._init_pipeline_viewer()
        self._init_menu_bar()
        self._init_top_actions()
        self._restaurar_idioma_ui()
        self._r_runtime_service.atualizar_menu_backend_r()
        self._aplicar_estilo_interface()
        self._restaurar_layout_ui()
        self._help_controller.aplicar_dicas_interface()
        self._ensure_status_icons()

        self._help_controller.atualizar_dica_interface()
        self._atualizar_pipeline_viewer()
        self._set_active(False)

        # Pacotes/blocos automáticos de R ficam sob demanda para evitar fechamento no startup.
        self._set_status(
            "Pacotes automáticos de R carregam sob demanda pelo menu/botão."
            if self._ui_language == "pt-BR"
            else "Automatic R packages now load on demand from the menu/button."
        )
        registrar_trilha_startup("Fim de StatBlocksMainWindow.__init__")

    def _diretorio_base_execucao(self) -> Path:
        """Retorna o diretorio base da execucao atual."""
        return self._user_data_service.diretorio_base_execucao()

    def _diretorio_dados_usuario(self) -> Path:
        """Retorna a pasta externa usada para dados e projetos do usuario."""
        return self._user_data_service.diretorio_dados_usuario()

    def _diretorio_dados_usuario_data(self) -> Path:
        """Retorna a subpasta padrao para bases de dados do usuario."""
        return self._user_data_service.diretorio_dados_usuario_data()

    def _diretorio_projetos_usuario(self) -> Path:
        """Retorna a subpasta padrao para projetos salvos do usuario."""
        return self._user_data_service.diretorio_projetos_usuario()

    def _diretorio_exportacoes_usuario(self) -> Path:
        """Retorna a subpasta padrao para arquivos exportados pelo usuario."""
        return self._user_data_service.diretorio_exportacoes_usuario()

    def _garantir_diretorio_dados_usuario(self) -> Path:
        """Cria a estrutura externa do usuario ao lado do executavel quando necessario."""
        return self._user_data_service.garantir_diretorio_dados_usuario()

    def _copiar_bases_exemplo_para_dados_usuario(self, pasta: Path) -> None:
        """Replica as bases de exemplo para dados_usuario/data sem sobrescrever o usuario."""
        self._user_data_service.copiar_bases_exemplo_para_dados_usuario(pasta)

    def _copiar_recursos_auto_generator_para_dados_usuario(self) -> None:
        """Replica cache e modulos auto-gerados do bundle para a pasta externa do usuario."""
        self._user_data_service.copiar_recursos_auto_generator_para_dados_usuario()

    def _registrar_erro_inicializacao(self, contexto: str, exc: Exception) -> None:
        """Grava erros de inicializacao sem derrubar a aplicacao inteira."""
        try:
            logs_dir = self._diretorio_dados_usuario() / "logs"
            logs_dir.mkdir(parents=True, exist_ok=True)
            log_path = logs_dir / "inicializacao.log"
            detalhe = "".join(traceback.format_exception(type(exc), exc, exc.__traceback__))
            with log_path.open("a", encoding="utf-8") as arquivo:
                arquivo.write(f"[{datetime.now().isoformat()}] {contexto}\n{detalhe}\n")
        except Exception:
            pass

    def _inicializacao_segura_pos_janela(self) -> None:
        """Executa a inicializacao pesada apos a janela abrir, com tratamento de falha."""
        if not getattr(self, "_startup_auto_packages_enabled", False):
            return
        try:
            self._inicializar_pacotes_padrao()
        except Exception as exc:
            self._registrar_erro_inicializacao("Falha ao inicializar pacotes padrao.", exc)
            self._set_status("Falha na inicializacao automatica de pacotes. Veja dados_usuario/logs/inicializacao.log.")
            QMessageBox.warning(
                self,
                self._tr("app_title"),
                "Falha ao inicializar alguns pacotes automaticos. "
                "A aplicacao continuara aberta. Consulte dados_usuario/logs/inicializacao.log.",
            )

    def _salvar_backup_projeto_usuario(self) -> None:
        """Salva uma copia automatica do pipeline atual na pasta do usuario."""
        try:
            nodes = self.graph.all_nodes()
        except Exception:
            nodes = []
        if not nodes:
            return
        projetos_dir = self._diretorio_projetos_usuario()
        projetos_dir.mkdir(parents=True, exist_ok=True)
        destino = projetos_dir / "ultimo_pipeline.statblocks"
        self.graph.save_session(str(destino))

    def _limpar_output_transitorio(self) -> None:
        """Apaga artefatos temporarios de execucao ao fechar o programa."""
        self._user_data_service.limpar_output_transitorio(Path("output"))

    def _abrir_pasta_dados_usuario(self) -> None:
        """Abre a pasta externa usada para novas tabelas e arquivos do usuario."""
        pasta = self._garantir_diretorio_dados_usuario()
        ok = QDesktopServices.openUrl(QUrl.fromLocalFile(str(pasta.resolve())))
        if ok:
            self._set_status(self._tr("open_user_data_folder_status", path=str(pasta)))
            return
        self._set_status(self._tr("open_user_data_folder_fail"))
        QMessageBox.warning(self, self._tr("file_menu"), self._tr("open_user_data_folder_fail"))

    def _caminho_exportacao_padrao(self, nome_arquivo: str) -> Path:
        """Monta um caminho padrao em dados_usuario/exportacoes para salvar arquivos."""
        return self._user_data_service.caminho_exportacao_padrao(nome_arquivo)

    def _set_status(self, mensagem: str, timeout_ms: int = 0) -> None:
        """Atualiza a barra de status de forma centralizada."""
        try:
            self.statusBar().showMessage(str(mensagem), int(timeout_ms))
        except Exception:
            pass

    def _tr(self, key: str, **kwargs) -> str:
        """Traduz textos da interface com base no idioma atual."""
        return translate(getattr(self, "_ui_language", "pt-BR"), key, **kwargs)

    def _mapa_nomes_blocos(self) -> dict[str, str]:
        """Retorna o mapa de traducoes dos blocos manuais por tipo."""
        return self._node_presentation_service.mapa_nomes_blocos()

    def _nome_bloco_traduzido(self, node_type: str | None, fallback: str = "") -> str:
        """Traduz o nome exibido de um bloco manual; auto-blocos mantem o nome da funcao."""
        return self._node_presentation_service.nome_bloco_traduzido(node_type, fallback)

    def _nome_exibicao_no(self, node: object) -> str:
        """Retorna o nome do no conforme o idioma atual."""
        return self._node_presentation_service.nome_exibicao_no(node)

    def _titulo_bloco_auto(self, pacote: str, funcao: str) -> str:
        """Retorna titulo traduzivel para blocos auto-gerados."""
        return self._node_presentation_service.titulo_bloco_auto(pacote, funcao)

    def _traduzir_categoria_auto(self, categoria: str) -> str:
        """Traduz categorias vindas do cache dos pacotes R."""
        return self._node_presentation_service.traduzir_categoria_auto(categoria)

    def _atualizar_nomes_dos_nos(self) -> None:
        """Atualiza nomes dos blocos manuais ja criados ao trocar idioma."""
        self._node_presentation_service.atualizar_nomes_dos_nos()

    def _restaurar_idioma_ui(self) -> None:
        """Restaura idioma salvo e reaplica textos principais."""
        self._theme_manager.restaurar_idioma_ui()

    def _definir_idioma(self, language: str, persist: bool = True) -> None:
        """Define o idioma principal da interface."""
        self._theme_manager.definir_idioma(language, persist=persist)

    def _aplicar_textos_interface(self) -> None:
        """Atualiza os textos principais da interface para o idioma ativo."""
        self._theme_manager.aplicar_textos_interface()

    def _recarregar_filtro_categorias(self) -> None:
        """Atualiza os nomes exibidos no filtro de categorias."""
        categorias = [
            ("all", self._tr("all_categories")),
            ("inputs", self._tr("cat_inputs")),
            ("transforms", self._tr("cat_transforms")),
            ("plots", self._tr("cat_plots")),
            ("stats", self._tr("cat_stats")),
            ("export", self._tr("cat_export")),
            ("packages", self._tr("cat_packages")),
        ]
        atual = self._category_filter.currentData()
        self._category_filter.blockSignals(True)
        self._category_filter.clear()
        for key, label in categorias:
            self._category_filter.addItem(label, key)
        idx = self._category_filter.findData(atual)
        self._category_filter.setCurrentIndex(max(0, idx))
        self._category_filter.blockSignals(False)

    def _configurar_widgets_embutidos_no(self, node: object) -> None:
        """Ajusta z-order e popup de combos embutidos no no visual."""
        widgets_attr = getattr(node, "widgets", None)
        widgets = widgets_attr() if callable(widgets_attr) else widgets_attr
        if not isinstance(widgets, dict):
            return
        total = len(widgets)
        for idx, (_prop, widget_proxy) in enumerate(widgets.items()):
            try:
                widget_proxy.setZValue(200 + (total - idx))
            except Exception:
                pass
            if not hasattr(widget_proxy, "get_custom_widget"):
                continue
            try:
                custom_widget = widget_proxy.get_custom_widget()
            except Exception:
                continue
            if not isinstance(custom_widget, QComboBox):
                continue
            custom_widget.setMaxVisibleItems(12)
            custom_widget.setStyleSheet("QComboBox { combobox-popup: 1; }")
            self._nodegraph_bootstrap_manager.instalar_filtro_combo(custom_widget)

    def _tipo_no(self, node: object) -> str:
        """Retorna o identificador de tipo do no de forma segura."""
        return self._node_registry_service.tipo_no(node)

    def _info_no_auto(self, node: object) -> dict[str, object]:
        """Retorna os metadados de um bloco auto-gerado, se existirem."""
        return dict(self._auto_node_info.get(self._tipo_no(node), {}) or {})

    def _eh_no_auto(self, node: object) -> bool:
        """Indica se o no foi gerado automaticamente a partir de pacote R."""
        return bool(self._info_no_auto(node))

    def _listar_arquivos_disponiveis(self, extensoes: tuple[str, ...] | None = None) -> list[str]:
        """Lista arquivos de entrada em `dados_usuario/data` e `data/`."""
        return self._properties_controller.listar_arquivos_disponiveis(extensoes)
    def _extensoes_entrada_para_no(self, node: object) -> tuple[str, ...]:
        """Mapeia um bloco de entrada para extensoes de arquivo sugeridas."""
        return self._properties_controller.extensoes_entrada_para_no(node)
    def _sugestoes_planilhas_excel(self, node: object) -> list[str]:
        """Retorna abas sugeridas para um arquivo XLSX selecionado."""
        return self._properties_controller.sugestoes_planilhas_excel(node)
    def _extrair_caminho_sqlite(self, connection_text: str) -> Path | None:
        """Extrai o caminho de banco SQLite de uma string de conexao simples."""
        return self._properties_controller.extrair_caminho_sqlite(connection_text)
    def _sugestoes_query_sql(self, node: object) -> list[str]:
        """Gera consultas SQL simples a partir das tabelas do banco selecionado."""
        return self._properties_controller.sugestoes_query_sql(node)
    def _sugestoes_formula(self, numericas: list[str], categoricas: list[str], todas: list[str]) -> list[str]:
        """Monta formulas sugeridas para blocos estatisticos."""
        return self._properties_controller.sugestoes_formula(numericas, categoricas, todas)
    def _sugestoes_condicao(self, numericas: list[str], categoricas: list[str]) -> list[str]:
        """Monta filtros comuns para blocos de selecao/filtragem."""
        return self._properties_controller.sugestoes_condicao(numericas, categoricas)
    def _sugestoes_mutate(self, numericas: list[str], categoricas: list[str]) -> list[str]:
        """Monta expressoes sugeridas para mutate."""
        return self._properties_controller.sugestoes_mutate(numericas, categoricas)
    def _sugestoes_bool(self) -> list[str]:
        """Valores booleanos comuns em R."""
        return self._properties_controller.sugestoes_bool()
    def _classificar_argumento_auto(self, node: object, prop: str) -> dict[str, object] | None:
        """Infere o tipo de entrada adequado para argumentos de blocos auto-gerados."""
        return self._properties_controller.classificar_argumento_auto(node, prop)
    def _sugestoes_contextuais_propriedade(self, node: object, prop: str) -> dict[str, object] | None:
        """Define sugestoes e tipo de entrada para cada propriedade contextual."""
        return self._properties_controller.sugestoes_contextuais_propriedade(node, prop)
    def _substituir_widget_propriedade(self, editor: object, prop: str, novo_widget: QWidget) -> QWidget:
        """Substitui o widget de uma propriedade no painel mantendo a posicao visual."""
        return self._properties_controller.substituir_widget_propriedade(editor, prop, novo_widget)
    def _aplicar_entradas_contextuais_painel(self, node: object) -> None:
        """Adapta o painel de propriedades para usar seletores contextuais por campo."""
        self._properties_controller.aplicar_entradas_contextuais_painel(node)
    def _set_active(self, ativo: bool) -> None:
        """Define modo ativo/inativo e atualiza status."""
        self._graph_controller.set_active(ativo)
    def _set_edit_lock(self, locked: bool) -> None:
        """Bloqueia/desbloqueia edicao dos blocos."""
        self._graph_controller.set_edit_lock(locked)
    def _ensure_status_icons(self) -> None:
        """Cria os icones de status (bolinhas) usados nos nos."""
        self._graph_controller.ensure_status_icons()
    def _iter_pipes(self):
        """Itera todas as conexoes (pipes) do grafo."""
        return self._graph_controller.iter_pipes()
    def _apply_pipeline_visual_state(self, state: str) -> None:
        """Aplica cores/indicadores de estado (Run/Pause/Stop) no grafo."""
        self._graph_controller.apply_pipeline_visual_state(state)
    def _on_graph_changed(self, *args, **kwargs) -> None:
        """Quando o grafo muda, volta ao modo edicao e atualiza DAG."""
        try:
            self._graph_controller.on_graph_changed(*args, **kwargs)
        except Exception as exc:
            self._registrar_erro_inicializacao("Falha ao reagir a mudanca no grafo.", exc)
            self.statusBar().showMessage("Falha ao atualizar o grafo.")
    def _on_port_connected(self, in_port, out_port) -> None:
        """Valida conexoes entre portas e bloqueia edicao quando necessario."""
        try:
            if self._edit_locked:
                try:
                    out_port.disconnect_from(in_port, push_undo=False, emit_signal=False)
                except Exception:
                    pass
                QMessageBox.information(
                    self,
                    self._tr("edit_locked"),
                    self._tr("edit_locked_message"),
                )
                return

            ok, motivo = self._pipeline_validation_service.connection_valid(in_port, out_port)
            if not ok:
                try:
                    out_port.disconnect_from(in_port, push_undo=False, emit_signal=False)
                except Exception:
                    pass
                if motivo:
                    QMessageBox.warning(self, self._tr("invalid_connection_title"), motivo)
                return

            if self._pipeline_validation_service.connection_creates_cycle():
                try:
                    out_port.disconnect_from(in_port, push_undo=False, emit_signal=False)
                except Exception:
                    pass
                QMessageBox.warning(
                    self,
                    self._tr("invalid_connection_title"),
                    self._tr("invalid_cycle_message"),
                )
                return

            self._on_graph_changed()
        except Exception as exc:
            self._registrar_erro_inicializacao("Falha ao conectar portas no grafo.", exc)
            self.statusBar().showMessage("Falha ao conectar portas.")
    # ------------------------------------------------------------------
    # Topo: botoes principais
    # ------------------------------------------------------------------
    def _init_top_actions(self) -> None:
        """Cria o painel superior com botoes principais."""
        self._top_actions_manager.init_top_actions()

    # ------------------------------------------------------------------
    # Menu bar: arquivos, blocos, pacotes, exportacao, ajuda
    # ------------------------------------------------------------------
    def _init_menu_bar(self) -> None:
        """Cria a barra de menu principal."""
        self._menu_bar_manager.init_menu_bar()

    def _definir_tema(self, tema: str) -> None:
        """Alterna entre tema claro e escuro."""
        self._theme_manager.definir_tema(tema)

    def _ajustar_fonte_interface(self, delta: int) -> None:
        """Ajusta tamanho global da fonte da interface."""
        self._theme_manager.ajustar_fonte_interface(delta)

    def _salvar_layout_ui(self) -> None:
        """Salva layout da janela (docks e geometria)."""
        self._layout_manager.salvar_layout_ui()

    def _restaurar_layout_ui(self) -> None:
        """Restaura layout salvo previamente."""
        self._layout_manager.restaurar_layout_ui()

    def _resetar_layout_ui(self) -> None:
        """Reseta layout para estado padrao."""
        self._layout_manager.resetar_layout_ui()

    def _organizar_docks_laterais(self) -> None:
        """Organiza os docks da direita em pilha vertical redimensionavel."""
        self._layout_manager.organizar_docks_laterais()

    def _aplicar_proporcao_inicial_docks(self) -> None:
        """Aplica a proporcao inicial 25/50/25 entre as colunas da janela."""
        self._layout_manager.aplicar_proporcao_inicial_docks()

    # ------------------------------------------------------------------
    # Sidebar com busca e blocos
    # ------------------------------------------------------------------
    def _init_sidebar(self) -> None:
        """Cria a sidebar com busca, pacotes e lista de blocos."""
        self._blocks_dock_manager.init_sidebar()

    def _aplicar_estilo_interface(self) -> None:
        """Aplica estilo opaco para menus e listas, evitando sobreposicao visual."""
        self._theme_manager.aplicar_estilo_interface()

    def _resumo_inteligente_bloco(
        self,
        node_type: str,
        nome: str,
        help_pkg: str | None = None,
        help_func: str | None = None,
    ) -> str:
        """Gera um tooltip enriquecido com resumo automatico."""
        linhas: list[str] = []
        dica = self._node_help_map.get(node_type, "")
        if dica:
            linhas.append(f"Resumo inteligente: {dica}")

        nome_txt = (nome or node_type or "").lower()
        if any(k in nome_txt for k in ["plot", "graf", "hist", "box", "heat", "pie", "bubble", "pairs", "scatter", "bar", "line", "violin", "density"]):
            linhas.append("Entrada: data (tabela). Saida: plot (grafico).")
        elif any(k in nome_txt for k in ["load", "import", "csv", "excel", "json", "sql", "txt", "tsv"]):
            linhas.append("Entrada: arquivo/consulta. Saida: data (tabela).")
        elif any(k in nome_txt for k in ["export"]):
            linhas.append("Entrada: data (tabela). Saida: arquivo exportado.")
        elif any(k in nome_txt for k in ["stats", "anova", "t-test", "regression", "correlation", "pca"]):
            linhas.append("Entrada: data (tabela). Saida: result (estatistica).")
        else:
            linhas.append("Entrada: data (tabela). Saida: result.")

        if help_pkg and help_func:
            linhas.append(f"Referencia R: {help_pkg}::{help_func}")

        linhas.append("Dica: passe o mouse nos parametros e use o help do R se tiver duvida.")
        return "\n".join(linhas)

    def _init_bottom_panel(self) -> None:
        """Cria o painel inferior com script R e preview."""
        self._results_dock_manager.init_bottom_panel()

    def _maximize_bottom_results_panel(self) -> None:
        """Expande o painel inferior para ocupar a area util da janela."""
        self._results_dock_manager.maximize_bottom_results_panel()

    def _restore_bottom_results_panel(self) -> None:
        """Restaura o painel inferior ao layout padrao da janela."""
        self._results_dock_manager.restore_bottom_results_panel()

    # ------------------------------------------------------------------
    # Painel de propriedades
    # ------------------------------------------------------------------
    def _init_properties_panel(self) -> None:
        """Cria painel para editar propriedades de blocos."""
        self._properties_dock_manager.init_properties_panel()

    def _init_help_panel(self) -> None:
        """Cria painel fixo com dicas detalhadas."""
        self._help_dock_manager.init_help_panel()

    def _init_pipeline_viewer(self) -> None:
        """Cria um painel simples para visualizar o DAG."""
        self._pipeline_dock_manager.init_pipeline_viewer()

    # ------------------------------------------------------------------
    # Geracao automatica de blocos R
    # ------------------------------------------------------------------
    def _gerar_blocos_auto(self, silent: bool = False) -> None:
        """Gera blocos automaticos dos pacotes stats e ggplot2."""
        self._package_service.gerar_blocos_auto(silent=silent)

    # ------------------------------------------------------------------
    # Pipeline: executar + exportar
    # ------------------------------------------------------------------
    def _r_png_device_cmd(self, output_path: Path) -> str:
        """Monta comando R para PNG em alta resolucao."""
        return self._execution_artifact_service.r_png_device_cmd(output_path)

    def _hash_script(self, prefixo: str, script: str) -> str:
        """Cria assinatura deterministica para cache de execucao."""
        return self._execution_artifact_service.hash_script(prefixo, script)

    def _artefatos_existem(self, paths: list[Path]) -> bool:
        """Confere se todos os artefatos esperados ainda existem."""
        return self._execution_artifact_service.artefatos_existem(paths)

    def _carregar_cache_execucao_disco(self) -> None:
        """Carrega cache de execucao salvo em disco."""
        self._execution_artifact_service.carregar_cache_execucao_disco()

    def _persistir_cache_execucao_disco(self) -> None:
        """Persiste cache de execucao em disco para reutilizacao futura."""
        self._execution_artifact_service.persistir_cache_execucao_disco()

    def _reusar_cache_execucao(
        self,
        cache_key: str,
        script_text: str,
        on_finish,
    ) -> bool:
        """Reutiliza artefatos de uma execucao anterior quando possivel."""
        return self._execution_artifact_service.reusar_cache_execucao(
            cache_key, script_text, on_finish
        )

    def _salvar_cache_execucao(
        self,
        cache_key: str,
        plot_map: dict[str, Path],
        table_map: dict[str, Path],
        stats_map: dict[str, Path],
    ) -> None:
        """Registra os artefatos gerados para reutilizacao posterior."""
        self._execution_artifact_service.salvar_cache_execucao(
            cache_key, plot_map, table_map, stats_map
        )

    def _coletar_subgrafo_ate_no(self, target_node: object) -> list[object]:
        """Coleta o subgrafo necessario para executar ate o no alvo."""
        return self._pipeline_execution_service.coletar_subgrafo_ate_no(target_node)
    def _run_pipeline_clicked(self) -> None:
        """Dispara a execucao completa do pipeline."""
        self._pipeline_execution_service.run_pipeline_clicked()
    def _executar_pipeline_ate_no_selecionado(self) -> None:
        """Executa somente o trecho do pipeline ate o no selecionado."""
        self._pipeline_execution_service.executar_pipeline_ate_no_selecionado()
    def _executar_pipeline(self) -> None:
        """Gera pipeline.R e executa via QProcess."""
        self._pipeline_execution_service.executar_pipeline()
    def _executar_pipeline_com_nos(self, nodes: list[object], alvo_nome: str | None = None) -> None:
        """Executa um conjunto de nos conectado e ordenado."""
        self._pipeline_execution_service.executar_pipeline_com_nos(nodes, alvo_nome)
    def _coletar_arquivos_entrada_pipeline(self, nodes: list[object]) -> list[Path]:
        """Coleta arquivos de entrada locais referenciados pelos blocos Load*."""
        return self._export_service.coletar_arquivos_entrada_pipeline(nodes)
    def _montar_rmarkdown_reprodutivel(self, script_r: str) -> str:
        """Monta um RMarkdown simples para reproducao cientifica."""
        return self._export_service.montar_rmarkdown_reprodutivel(script_r)
    def _pause_pipeline(self) -> None:
        """Pausa a execucao do Rscript (se suportado)."""
        self._r_runtime_service.pause_pipeline()
    def _stop_pipeline(self) -> None:
        """Interrompe a execucao do Rscript."""
        self._r_runtime_service.stop_pipeline()
    def _on_property_changed(self, node, prop_name: str, value: object) -> None:
        """Reage a alteracoes de propriedades dos nos."""
        try:
            self._properties_controller.on_property_changed(node, prop_name, value)
        except Exception as exc:
            self._registrar_erro_inicializacao(
                f"Falha ao reagir a propriedade '{prop_name}' do bloco '{self._nome_exibicao_no(node)}'.",
                exc,
            )
            self.statusBar().showMessage("Falha ao atualizar propriedades do bloco.")
    def _on_node_selected(self, node) -> None:
        """Ao clicar em um bloco de grafico, mostra o preview na guia Graficos."""
        try:
            self._results_controller.handle_node_selected(node)
        except Exception as exc:
            self._registrar_erro_inicializacao(
                f"Falha ao selecionar bloco '{self._nome_exibicao_no(node)}'.",
                exc,
            )
            self.statusBar().showMessage("Falha ao selecionar o bloco.")

    def _on_node_selection_changed(self, selected_nodes, _deselected_nodes) -> None:
        """Sincroniza o contexto visivel quando a selecao muda."""
        try:
            self._results_controller.handle_node_selection_changed(selected_nodes)
        except Exception as exc:
            alvo = selected_nodes[0] if selected_nodes else None
            nome = self._nome_exibicao_no(alvo) if alvo is not None else "desconhecido"
            self._registrar_erro_inicializacao(
                f"Falha ao sincronizar selecao do bloco '{nome}'.",
                exc,
            )
            self.statusBar().showMessage("Falha ao sincronizar a selecao.")

    def _formatar_script_r(self, script: str) -> str:
        """Formata o script R de forma simples e legivel."""
        return self._pipeline_topology_service.formatar_script_r(script)

    def _zoom_in(self) -> None:
        """Aumenta o zoom do canvas."""
        viewer = self.graph.viewer()
        viewer.set_zoom(viewer.get_zoom() + 0.1)

    def _zoom_out(self) -> None:
        """Diminui o zoom do canvas."""
        viewer = self.graph.viewer()
        viewer.set_zoom(viewer.get_zoom() - 0.1)

    def _reset_zoom(self) -> None:
        """Reseta o zoom do canvas."""
        self.graph.viewer().set_zoom(0.0)

    def _atualizar_pipeline_viewer(self) -> None:
        """Atualiza o painel de visualizacao do DAG."""
        self._pipeline_topology_service.atualizar_pipeline_viewer()

    def resizeEvent(self, event) -> None:
        """Recarrega a imagem quando a janela muda de tamanho."""
        super().resizeEvent(event)
        # O ajuste de zoom/fit e tratado pela propria view.
        return

    def _ler_funcoes_cache(self, pacote: str) -> list[dict]:
        """Le o cache JSON do pacote R para listar funcoes."""
        return self._package_service.ler_funcoes_cache(pacote)

    def _io_descricao_impl(self, node_type: str, node: object | None) -> tuple[list[str], list[str]]:
        """Implementacao concreta da descricao de entradas e saidas dos blocos."""
        return self._help_catalog_service.io_descricao(node_type, node)

    def _remover_selecionados(self) -> None:
        """Remove nos selecionados do grafo."""
        try:
            selecionados = self.graph.selected_nodes()
            if selecionados:
                self.graph.delete_nodes(selecionados)
        except Exception:
            # Se falhar, ignora silenciosamente.
            pass

    def _inicializar_pacotes_padrao(self) -> None:
        """Carrega pacotes estatisticos/probabilisticos por padrao."""
        self._package_service.inicializar_pacotes_padrao()

    def closeEvent(self, event) -> None:
        """Persiste configuracoes de UX ao fechar a aplicacao."""
        try:
            self._salvar_layout_ui()
        except Exception:
            pass
        try:
            if self._help_thread is not None and self._help_thread.isRunning():
                self._help_thread.quit()
                self._help_thread.wait(1500)
        except Exception:
            pass
        try:
            if self._package_sync_thread is not None and self._package_sync_thread.isRunning():
                self._package_sync_thread.quit()
                self._package_sync_thread.wait(1500)
        except Exception:
            pass
        try:
            self._salvar_backup_projeto_usuario()
        except Exception as exc:
            self._registrar_erro_inicializacao("Falha ao salvar backup automatico do projeto.", exc)
        try:
            self._limpar_output_transitorio()
        except Exception as exc:
            self._registrar_erro_inicializacao("Falha ao limpar pasta output.", exc)
        super().closeEvent(event)


def _is_number(value: str) -> bool:
    """Verifica se uma string pode ser convertida para float."""
    try:
        float(value.replace(",", "."))
        return True
    except ValueError:
        return False


def main() -> None:
    """Ponto de entrada da aplicacao."""
    sys.excepthook = registrar_falha_fatal
    registrar_trilha_startup("Inicio de main()")
    app = QApplication([])
    app.setWindowIcon(QIcon(str(ROOT / "statblocks" / "assets" / "app_icon.png")))
    try:
        registrar_trilha_startup("Antes de criar a janela principal")
        window = StatBlocksMainWindow()
    except Exception as exc:
        registrar_falha_fatal(type(exc), exc, exc.__traceback__)
        QMessageBox.critical(
            None,
            "BGR - Block Graphic R",
            "A aplicacao falhou durante a inicializacao.\n"
            "Consulte dados_usuario/logs/falha_fatal.log para diagnostico.",
        )
        return
    registrar_trilha_startup("Janela principal criada")
    window.show()
    registrar_trilha_startup("Janela principal exibida")
    app.exec()
    registrar_trilha_startup("app.exec() encerrado")


if __name__ == "__main__":
    main()
