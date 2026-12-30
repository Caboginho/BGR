"""
Autor: George Silva Alves
Data: 21/03/2026
Descricao: Gerencia o dock esquerdo com busca, pacotes e biblioteca de blocos.
"""

from __future__ import annotations

from PySide6.QtCore import Qt, QStringListModel
from PySide6.QtWidgets import (
    QComboBox,
    QCompleter,
    QDockWidget,
    QLineEdit,
    QListWidget,
    QPushButton,
    QVBoxLayout,
    QWidget,
)


class BlocksDockManager:
    """Centraliza a criacao do dock de biblioteca de blocos."""

    def __init__(self, window) -> None:
        self._window = window

    def init_sidebar(self) -> None:
        """Cria a sidebar com busca, pacotes e lista de blocos."""
        w = self._window
        dock = QDockWidget(w._tr("dock_blocks"), w)
        dock.setObjectName("dock_blocos")
        dock.setAllowedAreas(Qt.LeftDockWidgetArea)
        dock.setFeatures(QDockWidget.DockWidgetClosable | QDockWidget.DockWidgetMovable)
        dock.setMinimumWidth(280)
        dock.setMaximumWidth(460)
        w._dock_sidebar = dock

        container = QWidget()
        layout = QVBoxLayout(container)
        layout.setContentsMargins(8, 8, 8, 8)
        layout.setSpacing(6)

        w._search_input = QLineEdit()
        w._search_input.setPlaceholderText(w._tr("search_blocks"))
        w._search_input.textChanged.connect(w._block_library_controller.filtrar_blocos)
        w._search_completer = QCompleter()
        w._search_completer.setCaseSensitivity(Qt.CaseInsensitive)
        w._search_completer.setFilterMode(Qt.MatchContains)
        w._search_input.setCompleter(w._search_completer)

        w._category_filter = QComboBox()
        w._category_filter.addItems(
            ["Todos", "Entradas", "Transformacoes", "Graficos", "Estatistica", "Exportacao", "Pacotes"]
        )
        w._category_filter.currentTextChanged.connect(w._block_library_controller.filtrar_blocos)

        w._package_search = QLineEdit()
        w._package_search.setPlaceholderText(w._tr("search_package"))
        w._package_search.returnPressed.connect(w._package_service.carregar_pacote_busca)
        w._package_model = QStringListModel([])
        w._package_completer = QCompleter()
        w._package_completer.setModel(w._package_model)
        w._package_completer.setCaseSensitivity(Qt.CaseInsensitive)
        w._package_completer.setFilterMode(Qt.MatchContains)
        w._package_search.setCompleter(w._package_completer)

        w._package_button = QPushButton(w._tr("load_package"))
        w._package_button.clicked.connect(w._package_service.carregar_pacote_busca)

        w._blocks_list = QListWidget()
        w._blocks_list.setSpacing(1)
        w._blocks_list.setAlternatingRowColors(True)
        w._blocks_list.setUniformItemSizes(True)
        w._blocks_list.itemDoubleClicked.connect(w._block_library_controller.adicionar_no_selecionado)
        w._blocks_list.itemSelectionChanged.connect(w._block_library_controller.on_block_list_selected)
        w._blocks_list.itemClicked.connect(w._block_library_controller.on_block_list_clicked)

        layout.addWidget(w._search_input)
        layout.addWidget(w._category_filter)
        layout.addWidget(w._package_search)
        layout.addWidget(w._package_button)
        layout.addWidget(w._blocks_list, 1)

        dock.setWidget(container)
        w.addDockWidget(Qt.LeftDockWidgetArea, dock)

        w._block_library_controller.carregar_blocos_sidebar()
        w._package_service.atualizar_autocomplete_pacotes()
