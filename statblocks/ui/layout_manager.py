"""
Autor: George Silva Alves
Data: 21/03/2026
Descricao: Gerencia persistencia e restauracao de layout da interface principal.
"""

from __future__ import annotations

from PySide6.QtCore import Qt, QSettings

from statblocks.i18n import SUPPORTED_LANGUAGES


UI_SETTINGS_ORGANIZATION = "GeorgeSilvaAlves"
UI_SETTINGS_APPLICATION = "BGR"
LAYOUT_SCHEMA_VERSION = 3


def criar_ui_settings() -> QSettings:
    """Cria o objeto de configuracao persistente da interface."""
    return QSettings(UI_SETTINGS_ORGANIZATION, UI_SETTINGS_APPLICATION)


class LayoutManager:
    """Centraliza salvamento, restauracao e reset do layout dos docks."""

    def __init__(self, window) -> None:
        self._window = window

    def ui_settings(self) -> QSettings:
        """Retorna o objeto de configuracao persistente do BGR."""
        return criar_ui_settings()

    def salvar_layout_ui(self) -> None:
        """Salva geometria, estado dos docks e preferencias visuais basicas."""
        w = self._window
        settings = self.ui_settings()
        settings.setValue("layoutSchemaVersion", LAYOUT_SCHEMA_VERSION)
        settings.setValue("geometry", w.saveGeometry())
        settings.setValue("windowState", w.saveState())
        settings.setValue("didacticMode", w._didactic_mode)
        settings.setValue("themeMode", w._theme_mode)
        settings.setValue("uiLanguage", w._ui_language)
        w.statusBar().showMessage(w._tr("saved_layout"))

    def restaurar_layout_ui(self) -> None:
        """Restaura o layout salvo quando o schema e compativel."""
        w = self._window
        settings = self.ui_settings()
        geometry = settings.value("geometry")
        window_state = settings.value("windowState")
        didactic_mode = settings.value("didacticMode")
        theme_mode = settings.value("themeMode")
        language = settings.value("uiLanguage")
        schema_raw = settings.value("layoutSchemaVersion", 0)

        try:
            schema_version = int(schema_raw)
        except (TypeError, ValueError):
            schema_version = 0

        layout_compativel = schema_version == LAYOUT_SCHEMA_VERSION

        if layout_compativel and geometry is not None:
            try:
                w.restoreGeometry(geometry)
            except Exception:
                pass

        if isinstance(language, str) and language:
            language = language if language in SUPPORTED_LANGUAGES else "pt-BR"
            if language != w._ui_language:
                w._definir_idioma(language, persist=False)
            else:
                w._ui_language = language
        if isinstance(theme_mode, str) and theme_mode:
            w._theme_mode = theme_mode
        if isinstance(didactic_mode, str) and didactic_mode:
            w._didactic_mode = didactic_mode

        restored = False
        if layout_compativel and window_state is not None:
            try:
                restored = bool(w.restoreState(window_state))
            except Exception:
                restored = False

        if not restored:
            self._mostrar_docks_padrao()
            self.organizar_docks_laterais()
            self.aplicar_proporcao_inicial_docks()

        w._theme_manager.definir_tema(w._theme_mode)
        w._didactic_mode_controller.definir_modo_didatico(w._didactic_mode)

    def resetar_layout_ui(self) -> None:
        """Reseta o layout para o estado padrao da aplicacao."""
        w = self._window
        self._mostrar_docks_padrao()
        self.organizar_docks_laterais()
        self.aplicar_proporcao_inicial_docks()
        w._didactic_mode_controller.definir_modo_didatico("hibrido")
        w.statusBar().showMessage(w._tr("layout_reset"))

    def organizar_docks_laterais(self) -> None:
        """Organiza os docks da direita em pilha vertical redimensionavel."""
        w = self._window
        if not all(
            hasattr(w, attr)
            for attr in ("_dock_properties", "_dock_help", "_dock_dag")
        ):
            return
        w.splitDockWidget(w._dock_properties, w._dock_help, Qt.Vertical)
        w.splitDockWidget(w._dock_help, w._dock_dag, Qt.Vertical)
        w.resizeDocks(
            [w._dock_properties, w._dock_help, w._dock_dag],
            [34, 33, 33],
            Qt.Vertical,
        )

    def aplicar_proporcao_inicial_docks(self) -> None:
        """Aplica a proporcao inicial 25/50/25 entre as colunas da janela."""
        w = self._window
        if not all(
            hasattr(w, attr)
            for attr in ("_dock_sidebar", "_dock_properties", "_dock_help", "_dock_dag")
        ):
            return
        largura_total = max(w.width(), 1200)
        largura_lateral = max(int(largura_total * 0.25), 280)
        w.resizeDocks(
            [w._dock_sidebar, w._dock_properties],
            [largura_lateral, largura_lateral],
            Qt.Horizontal,
        )

    def _mostrar_docks_padrao(self) -> None:
        """Garante que os docks essenciais voltem ao estado acoplado visivel."""
        w = self._window
        for dock in [
            getattr(w, "_dock_sidebar", None),
            getattr(w, "_dock_properties", None),
            getattr(w, "_dock_help", None),
            getattr(w, "_dock_dag", None),
            getattr(w, "_dock_bottom", None),
        ]:
            if dock is not None:
                try:
                    dock.setFloating(False)
                    dock.show()
                except Exception:
                    pass

        if hasattr(w, "_dock_sidebar"):
            w.addDockWidget(Qt.LeftDockWidgetArea, w._dock_sidebar)
        if hasattr(w, "_dock_properties"):
            w.addDockWidget(Qt.RightDockWidgetArea, w._dock_properties)
        if hasattr(w, "_dock_help"):
            w.addDockWidget(Qt.RightDockWidgetArea, w._dock_help)
        if hasattr(w, "_dock_dag"):
            w.addDockWidget(Qt.RightDockWidgetArea, w._dock_dag)
        if hasattr(w, "_dock_bottom"):
            w.addDockWidget(Qt.BottomDockWidgetArea, w._dock_bottom)
