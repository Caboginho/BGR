"""
Autor: George Silva Alves
Data: 24/03/2026
Descricao: Testes de regressao para blocos auto-gerados e biblioteca lateral.
"""

from __future__ import annotations

import os
import unittest

from PySide6.QtCore import QTimer
from PySide6.QtWidgets import QApplication

from NodeGraphQt.errors import NodeRegistrationError

from statblocks.blocks.auto_generator.r_block_generator import RBlockGenerator
from statblocks.controllers.block_library_controller import BlockLibraryController
from statblocks.ui.main_window import StatBlocksMainWindow


os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")


class TestAutoBlocks(unittest.TestCase):
    """Valida fluxos basicos de auto-blocos stats e ggplot2."""

    @classmethod
    def setUpClass(cls) -> None:
        cls._app = QApplication.instance() or QApplication([])

    def setUp(self) -> None:
        self.window = StatBlocksMainWindow()

    def tearDown(self) -> None:
        self.window.close()
        QTimer.singleShot(0, self._app.quit)
        self._app.exec()

    @property
    def _app(self):
        return self.__class__._app

    def _registrar_bloco_cacheado(self, pacote: str, func_name: str) -> str:
        gerador = RBlockGenerator()
        _, classes = gerador.carregar_blocos_do_cache(pacote)
        for cls in classes:
            try:
                self.window.graph.register_node(cls)
            except NodeRegistrationError:
                pass
        self.window._auto_functions_map[pacote] = self.window._package_service.ler_funcoes_cache(pacote)
        self.window._auto_loaded_packages.add(pacote)
        self.window._block_library_controller.carregar_blocos_sidebar()
        return f"statblocks.{gerador.class_name(pacote, func_name)}"

    def test_selecao_de_autoblocos_stats_e_ggplot2_nao_quebra(self) -> None:
        stats_node_type = self._registrar_bloco_cacheado("stats", "anova")
        ggplot_node_type = self._registrar_bloco_cacheado("ggplot2", "ggplot")

        node_stats = self.window.graph.create_node(stats_node_type)
        node_plot = self.window.graph.create_node(ggplot_node_type)

        self.window._on_node_selected(node_stats)
        self.window._on_node_selection_changed([node_stats], [])
        self.window._on_node_selected(node_plot)
        self.window._on_node_selection_changed([node_plot], [])

        self.assertIn("stats", self.window._auto_functions_map)
        self.assertIn("ggplot2", self.window._auto_functions_map)
        self.assertTrue(self.window._help_view.toPlainText().strip())

    def test_sidebar_suporta_muitos_autoblocos_sem_falha(self) -> None:
        self.window._auto_functions_map = {
            "stats": [
                {"name": f"func_{i}", "category": "Estatistica", "title": f"Funcao {i}", "args": ["x", "y"]}
                for i in range(120)
            ],
            "ggplot2": [
                {"name": f"geom_{i}", "category": "Graficos", "title": f"Geom {i}", "args": ["mapping", "data"]}
                for i in range(120)
            ],
        }

        self.window._block_library_controller.carregar_blocos_sidebar()

        self.assertGreater(self.window._blocks_list.count(), 200)
        item = self.window._blocks_list.item(self.window._blocks_list.count() - 1)
        self.assertIsNotNone(item.data(BlockLibraryController.SEARCH_TEXT_ROLE))

    def test_selecao_e_edicao_massiva_de_autoblocos_no_canvas(self) -> None:
        stats_type = self._registrar_bloco_cacheado("stats", "anova")
        ggplot_type = self._registrar_bloco_cacheado("ggplot2", "ggplot")

        tipos = [stats_type, ggplot_type] * 15
        nodes = []
        for idx, node_type in enumerate(tipos):
            node = self.window.graph.create_node(node_type)
            node.set_property("pos", [idx * 20, idx * 10], push_undo=False)
            info = self.window._auto_node_info.get(node_type, {})
            for arg in list(info.get("args", []) or [])[:1]:
                try:
                    node.set_property(str(arg), "x", push_undo=False)
                except Exception:
                    continue
            nodes.append(node)

        for node in nodes:
            self.window._on_node_selected(node)
            self.window._on_node_selection_changed([node], [])

        self.assertEqual(len(nodes), 30)
        self.assertTrue(self.window._help_view.toPlainText().strip())


if __name__ == "__main__":
    unittest.main()
