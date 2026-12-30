"""
Autor: George Silva Alves
Data: 24/03/2026
Descricao: Regressao para abrir projeto salvo grande e editar pipeline extenso.
"""

from __future__ import annotations

import os
import tempfile
import unittest
from pathlib import Path

from PySide6.QtCore import QTimer
from PySide6.QtWidgets import QApplication
from NodeGraphQt.errors import NodeRegistrationError

from statblocks.blocks.auto_generator.r_block_generator import RBlockGenerator
from statblocks.ui.main_window import StatBlocksMainWindow


os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")


class TestProjectLargeSession(unittest.TestCase):
    """Valida abertura de sessao grande e edicao subsequente do pipeline."""

    @classmethod
    def setUpClass(cls) -> None:
        cls._app = QApplication.instance() or QApplication([])

    @property
    def _app(self):
        return self.__class__._app

    def _registrar_pacote_cacheado(self, window: StatBlocksMainWindow, pacote: str, func_name: str) -> str:
        gerador = RBlockGenerator()
        _, classes = gerador.carregar_blocos_do_cache(pacote)
        for cls in classes:
            try:
                window.graph.register_node(cls)
            except NodeRegistrationError:
                pass
        funcoes = window._package_service.ler_funcoes_cache(pacote)
        window._auto_functions_map[pacote] = funcoes
        window._auto_loaded_packages.add(pacote)
        for func in funcoes:
            nome = str(func.get("name") or "").strip()
            if not nome:
                continue
            node_type = f"statblocks.{gerador.class_name(pacote, nome)}"
            window._auto_node_info[node_type] = {
                "package": pacote,
                "func": nome,
                "category": func.get("category", ""),
                "args": list(func.get("args", []) or []),
                "title": func.get("title", ""),
            }
        return f"statblocks.{gerador.class_name(pacote, func_name)}"

    def test_abrir_sessao_grande_e_editar_pipeline(self) -> None:
        window = StatBlocksMainWindow()
        stats_lm_type = self._registrar_pacote_cacheado(window, "stats", "lm")
        ggplot_type = self._registrar_pacote_cacheado(window, "ggplot2", "ggplot")

        with window._graph_controller.suspender_atualizacoes_canvas():
            load = window.graph.create_node("statblocks.LoadCSVNode")
            load.set_property("file_path", "botany_iris.csv", push_undo=False)
            load.set_property("pos", [0, 0], push_undo=False)
            anterior = load
            for idx in range(8):
                select = window.graph.create_node("statblocks.SelectColumnsNode")
                select.set_property("columns", "Sepal.Length,Petal.Length,Species", push_undo=False)
                select.set_property("pos", [220 * (idx + 1), idx * 20], push_undo=False)
                anterior.get_output("data").connect_to(select.get_input("data"))
                anterior = select
            lm = window.graph.create_node(stats_lm_type)
            lm.set_property("formula", "Petal.Length ~ Sepal.Length", push_undo=False)
            lm.set_property("pos", [2200, 0], push_undo=False)
            anterior.get_output("data").connect_to(lm.get_input("data"))
            ggplot = window.graph.create_node(ggplot_type)
            ggplot.set_property("mapping", "ggplot2::aes(x=Sepal.Length, y=Petal.Length)", push_undo=False)
            ggplot.set_property("pos", [2200, 180], push_undo=False)
            anterior.get_output("data").connect_to(ggplot.get_input("data"))

        with tempfile.TemporaryDirectory() as tmpdir:
            session_path = Path(tmpdir) / "grande.statblocks"
            window.graph.save_session(str(session_path))
            total_original = len(window.graph.all_nodes())
            window.close()
            QTimer.singleShot(0, self._app.quit)
            self._app.exec()

            reopened = StatBlocksMainWindow()
            tipos = reopened._project_service._tipos_nos_em_sessao(str(session_path))
            reopened._package_service.garantir_tipos_auto_registrados(tipos)
            with reopened._graph_controller.suspender_atualizacoes_canvas():
                reopened.graph.load_session(str(session_path))
            reopened._atualizar_pipeline_viewer()

            nodes = reopened.graph.all_nodes()
            self.assertEqual(len(nodes), total_original)
            self.assertTrue(any(reopened._node_registry_service.tem_papel(n, "stats", auto_node_info=reopened._auto_node_info) for n in nodes))
            self.assertTrue(any(reopened._node_registry_service.tem_papel(n, "plot", auto_node_info=reopened._auto_node_info) for n in nodes))

            alvo_select = next(n for n in nodes if reopened._node_registry_service.tipo_no(n) == "statblocks.SelectColumnsNode")
            reopened._on_node_selected(alvo_select)
            alvo_select.set_property("columns", "Sepal.Length,Species", push_undo=False)
            reopened._properties_controller.on_property_changed(alvo_select, "columns", "Sepal.Length,Species")
            self.assertEqual(alvo_select.get_texto("columns"), "Sepal.Length,Species")

            alvo_lm = next(n for n in nodes if reopened._node_registry_service.tipo_no(n) == stats_lm_type)
            reopened._on_node_selected(alvo_lm)
            alvo_lm.set_property("formula", "Petal.Length ~ Sepal.Width", push_undo=False)
            reopened._properties_controller.on_property_changed(alvo_lm, "formula", "Petal.Length ~ Sepal.Width")
            self.assertEqual(alvo_lm.get_texto("formula"), "Petal.Length ~ Sepal.Width")

            reopened.close()
            QTimer.singleShot(0, self._app.quit)
            self._app.exec()


if __name__ == "__main__":
    unittest.main()
