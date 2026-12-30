"""
Autor: George Silva Alves
Data: 21/03/2026
Descricao: Componentes de interface reutilizaveis do BGR.
"""

from statblocks.compat import ensure_distutils

ensure_distutils()

from .widgets import ManualWindow, PreviewGraphicsView, SuggestionPropertyComboBox
from .layout_manager import LayoutManager, criar_ui_settings
from .theme_manager import ThemeManager
from .top_actions_manager import TopActionsManager
from .menu_bar_manager import MenuBarManager
from .nodegraph_bootstrap_manager import NodeGraphBootstrapManager
from .docks import (
    BlocksDockManager,
    HelpDockManager,
    PipelineDockManager,
    PropertiesDockManager,
    ResultsDockManager,
)

__all__ = [
    "ManualWindow",
    "PreviewGraphicsView",
    "SuggestionPropertyComboBox",
    "LayoutManager",
    "ThemeManager",
    "TopActionsManager",
    "MenuBarManager",
    "NodeGraphBootstrapManager",
    "BlocksDockManager",
    "PropertiesDockManager",
    "HelpDockManager",
    "PipelineDockManager",
    "ResultsDockManager",
    "criar_ui_settings",
]
