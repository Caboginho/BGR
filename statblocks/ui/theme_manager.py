"""
Autor: George Silva Alves
Data: 21/03/2026
Descricao: Gerencia idioma, tema visual e textos dinamicos da interface.
"""

from __future__ import annotations

from statblocks.i18n import SUPPORTED_LANGUAGES
from statblocks.ui.layout_manager import criar_ui_settings


class ThemeManager:
    """Centraliza idioma, tema e refresh textual da interface."""

    def __init__(self, window) -> None:
        self._window = window

    def ui_settings(self):
        """Retorna as configuracoes persistentes da interface."""
        return criar_ui_settings()

    def restaurar_idioma_ui(self) -> None:
        """Restaura o idioma salvo na interface."""
        w = self._window
        idioma_salvo = self.ui_settings().value("uiLanguage", "pt-BR")
        self.definir_idioma(str(idioma_salvo), persist=False)

    def definir_idioma(self, language: str, persist: bool = True) -> None:
        """Define o idioma principal da interface."""
        w = self._window
        w._ui_language = language if language in SUPPORTED_LANGUAGES else "pt-BR"
        w._pipeline.set_language(w._ui_language)
        self.aplicar_textos_interface()
        if w._manual_window is not None:
            w._manual_window.set_language(w._ui_language)
        if persist:
            self.ui_settings().setValue("uiLanguage", w._ui_language)

    def aplicar_textos_interface(self) -> None:
        """Atualiza os textos principais da interface para o idioma ativo."""
        w = self._window
        w.setWindowTitle(w._tr("app_title"))
        if hasattr(w, "_toolbar_actions"):
            w.removeToolBar(w._toolbar_actions)
            w._toolbar_actions.deleteLater()
            del w._toolbar_actions
        w._init_top_actions()
        w._init_menu_bar()
        if hasattr(w, "_toolbar_actions"):
            w._toolbar_actions.setWindowTitle(w._tr("toolbar_actions"))
        if hasattr(w, "_mode_label"):
            modo = w._tr("mode_active") if getattr(w, "_is_active", False) else w._tr("mode_inactive")
            w._mode_label.setText(f"{w._tr('mode_prefix')} {modo}")
        if hasattr(w, "_backend_label"):
            w._backend_label.setText(f"{w._tr('backend_prefix')} {w._r_backend}")
        if hasattr(w, "_dock_sidebar"):
            w._dock_sidebar.setWindowTitle(w._tr("dock_blocks"))
        if hasattr(w, "_dock_bottom"):
            w._dock_bottom.setWindowTitle(w._tr("dock_results"))
        if hasattr(w, "_dock_properties"):
            w._dock_properties.setWindowTitle(w._tr("dock_properties"))
        if hasattr(w, "_dock_help"):
            w._dock_help.setWindowTitle(w._tr("dock_guide"))
        if hasattr(w, "_dock_dag"):
            w._dock_dag.setWindowTitle(w._tr("dock_pipeline"))
        if hasattr(w, "_search_input"):
            w._search_input.setPlaceholderText(w._tr("search_blocks"))
        if hasattr(w, "_package_search"):
            w._package_search.setPlaceholderText(w._tr("search_package"))
        if hasattr(w, "_package_button"):
            w._package_button.setText(w._tr("load_package"))
        if hasattr(w, "_results_context_label"):
            w._results_context_label.setText(w._tr("context_none"))
        if hasattr(w, "_btn_results_maximize"):
            w._btn_results_maximize.setText(w._tr("maximize_results"))
        if hasattr(w, "_btn_results_minimize"):
            w._btn_results_minimize.setText(w._tr("minimize_results"))
        if hasattr(w, "script_view"):
            w.script_view.setPlaceholderText(w._tr("placeholder_r_script"))
        if hasattr(w, "_log_view"):
            w._log_view.setPlaceholderText(w._tr("placeholder_logs"))
        if hasattr(w, "_help_view"):
            w._help_view.setPlaceholderText(w._tr("placeholder_help"))
        if hasattr(w, "_dag_view"):
            w._dag_view.setPlaceholderText(w._tr("placeholder_dag"))
        if hasattr(w, "_bottom_tabs"):
            w._bottom_tabs.setTabText(0, w._tr("tab_r_script"))
            w._bottom_tabs.setTabText(w._tab_index_graficos, w._tr("tab_plots"))
            w._bottom_tabs.setTabText(w._tab_index_tabelas, w._tr("tab_tables"))
            w._bottom_tabs.setTabText(w._tab_index_logs, w._tr("tab_logs"))
        if hasattr(w, "_preview_view") and w._preview_view._ensure_items():
            if w._preview_view._pixmap_item.pixmap().isNull():
                w._preview_view.set_message(w._tr("placeholder_plot"))
        if hasattr(w, "_category_filter"):
            w._recarregar_filtro_categorias()
        w._atualizar_nomes_dos_nos()
        if hasattr(w, "_blocks_list"):
            w._block_library_controller.carregar_blocos_sidebar()
        if hasattr(w, "_dag_view"):
            w._atualizar_pipeline_viewer()

    def definir_tema(self, tema: str) -> None:
        """Alterna entre tema claro e escuro."""
        w = self._window
        tema = (tema or "claro").strip().lower()
        if tema not in {"claro", "escuro"}:
            tema = "claro"
        w._theme_mode = tema
        if hasattr(w, "_acao_tema_claro"):
            w._acao_tema_claro.setChecked(tema == "claro")
        if hasattr(w, "_acao_tema_escuro"):
            w._acao_tema_escuro.setChecked(tema == "escuro")
        self.aplicar_estilo_interface()

    def ajustar_fonte_interface(self, delta: int) -> None:
        """Ajusta o tamanho global da fonte da interface."""
        w = self._window
        font = w.font()
        novo = max(8, min(18, font.pointSize() + int(delta)))
        font.setPointSize(novo)
        w.setFont(font)

    def aplicar_estilo_interface(self) -> None:
        """Aplica o tema claro ou escuro na janela principal."""
        w = self._window
        if getattr(w, "_theme_mode", "claro") == "escuro":
            w.setStyleSheet(
                """
                QMainWindow, QWidget {
                    background-color: #1f2937;
                    color: #e5e7eb;
                }
                QMenuBar, QMenu, QToolBar {
                    background-color: #111827;
                    color: #e5e7eb;
                }
                QMenu::item {
                    color: #e5e7eb;
                }
                QMenu::item:selected {
                    background-color: #374151;
                }
                QPlainTextEdit, QTextBrowser, QLineEdit, QComboBox, QListWidget, QTableWidget {
                    background-color: #0f172a;
                    color: #e2e8f0;
                    border: 1px solid #334155;
                    selection-background-color: #2563eb;
                    selection-color: #f8fafc;
                }
                QComboBox QAbstractItemView,
                QListView,
                QListWidget,
                QAbstractItemView {
                    background-color: #0f172a;
                    color: #f8fafc;
                    selection-background-color: #2563eb;
                    selection-color: #f8fafc;
                    border: 1px solid #475569;
                    outline: 0;
                }
                QTableWidget {
                    gridline-color: #334155;
                    alternate-background-color: #172033;
                }
                QTableWidget::item {
                    color: #f8fafc;
                    background-color: #0f172a;
                }
                QTableWidget::item:selected {
                    color: #f8fafc;
                    background-color: #2563eb;
                }
                QHeaderView::section {
                    background-color: #172033;
                    color: #f8fafc;
                    border: 1px solid #334155;
                    padding: 4px;
                }
                QTableCornerButton::section {
                    background-color: #172033;
                    border: 1px solid #334155;
                }
                QTabWidget::pane {
                    border: 1px solid #334155;
                }
                QTabBar::tab {
                    background-color: #172033;
                    color: #cbd5e1;
                    border: 1px solid #334155;
                    padding: 5px 10px;
                }
                QTabBar::tab:selected {
                    background-color: #2563eb;
                    color: #f8fafc;
                }
                QTabBar::tab:!selected {
                    margin-top: 2px;
                }
                QPushButton {
                    background-color: #172033;
                    color: #f8fafc;
                    border: 1px solid #475569;
                    padding: 4px 8px;
                }
                QPushButton:hover {
                    background-color: #1e293b;
                }
                QLabel {
                    color: #e5e7eb;
                }
                QDockWidget {
                    color: #e5e7eb;
                }
                QDockWidget::title {
                    background-color: #111827;
                    color: #f8fafc;
                    padding-left: 6px;
                    padding-top: 2px;
                    padding-bottom: 2px;
                }
                QToolTip {
                    background-color: #0f172a;
                    color: #f8fafc;
                    border: 1px solid #334155;
                }
                """
            )
            return
        w.setStyleSheet(
            """
            QMenu {
                background-color: #f3f4f6;
                border: 1px solid #9ca3af;
                padding: 4px;
            }
            QMenu::item {
                background-color: transparent;
                padding: 6px 24px 6px 12px;
                margin: 1px 0px;
            }
            QMenu::item:selected {
                background-color: #dbeafe;
                color: #111827;
            }
            QComboBox QAbstractItemView,
            QListView,
            QListWidget,
            QAbstractItemView {
                background-color: #ffffff;
                alternate-background-color: #f8fafc;
                selection-background-color: #dbeafe;
                selection-color: #111827;
                border: 1px solid #cbd5e1;
                outline: 0;
            }
            QListWidget::item {
                min-height: 22px;
                padding: 3px 6px;
            }
            QToolTip {
                background-color: #111827;
                color: #f9fafb;
                border: 1px solid #374151;
            }
            """
        )
