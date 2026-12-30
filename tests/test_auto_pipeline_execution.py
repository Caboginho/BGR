"""
Autor: George Silva Alves
Data: 24/03/2026
Descricao: Teste de regressao para execucao real de pipeline com auto-blocos.
"""

from __future__ import annotations

import os
import subprocess
import unittest
from pathlib import Path

from PySide6.QtCore import QTimer
from PySide6.QtWidgets import QApplication

from NodeGraphQt.errors import NodeRegistrationError

from statblocks.blocks.auto_generator.r_block_generator import RBlockGenerator
from statblocks.execution.r_runner import (
    construir_ambiente_r,
    executar_script_r_rscript,
    obter_executavel_rscript,
    salvar_script_r,
)
from statblocks.ui.main_window import StatBlocksMainWindow


os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")


class TestAutoPipelineExecution(unittest.TestCase):
    """Valida execucao real de pipeline conectado com auto-blocos stats + ggplot2."""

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

    def _registrar_pacote_cacheado(self, pacote: str, func_name: str) -> str:
        gerador = RBlockGenerator()
        _, classes = gerador.carregar_blocos_do_cache(pacote)
        funcoes = self.window._package_service.ler_funcoes_cache(pacote)
        for cls in classes:
            try:
                self.window.graph.register_node(cls)
            except NodeRegistrationError:
                pass
        self.window._auto_functions_map[pacote] = funcoes
        self.window._auto_loaded_packages.add(pacote)
        node_type = f"statblocks.{gerador.class_name(pacote, func_name)}"
        for func in funcoes:
            nome = str(func.get("name") or "").strip()
            if not nome:
                continue
            tipo = f"statblocks.{gerador.class_name(pacote, nome)}"
            self.window._auto_node_info[tipo] = {
                "package": pacote,
                "func": nome,
                "category": func.get("category", ""),
                "args": list(func.get("args", []) or []),
                "title": func.get("title", ""),
            }
        return node_type

    def _ggplot2_disponivel(self) -> bool:
        try:
            exe = obter_executavel_rscript("rscript")
            result = subprocess.run(
                [exe, "-e", "quit(status=if (!requireNamespace('ggplot2', quietly=TRUE)) 1 else 0)"],
                capture_output=True,
                text=True,
                env=construir_ambiente_r(),
            )
            return result.returncode == 0
        except Exception:
            return False

    def test_execucao_real_pipeline_stats_ggplot2_conectado(self) -> None:
        if not self._ggplot2_disponivel():
            self.skipTest("ggplot2 nao esta disponivel no runtime R desta maquina")

        stats_lm_type = self._registrar_pacote_cacheado("stats", "lm")
        ggplot_plot_type = self._registrar_pacote_cacheado("ggplot2", "ggplot")

        load = self.window.graph.create_node("statblocks.LoadCSVNode")
        lm = self.window.graph.create_node(stats_lm_type)
        ggplot = self.window.graph.create_node(ggplot_plot_type)

        load.set_property("file_path", "botany_iris.csv", push_undo=False)
        lm.set_property("formula", "Petal.Length ~ Sepal.Length", push_undo=False)
        ggplot.set_property(
            "mapping",
            "ggplot2::aes(x=Sepal.Length, y=Petal.Length)",
            push_undo=False,
        )

        load.get_output("data").connect_to(lm.get_input("data"))
        load.get_output("data").connect_to(ggplot.get_input("data"))

        nodes = self.window._pipeline_topology_service.coletar_nos_conectados()
        self.assertEqual(len(nodes), 3)

        script, erros = self.window._pipeline.gerar_script(nodes, plot_device="pdf")
        self.assertFalse(erros)
        script = self.window._r_runtime_service.injetar_libraries_automaticas(script, nodes)
        script = self.window._pipeline_topology_service.formatar_script_r(script)

        output_dir = Path("output")
        output_dir.mkdir(exist_ok=True)
        pdf_path = output_dir / "output.pdf"
        script_path = output_dir / "test_auto_pipeline_execution.R"
        if pdf_path.exists():
            pdf_path.unlink()

        salvar_script_r(script, script_path)
        executar_script_r_rscript(script_path)

        self.assertIn("library(ggplot2)", script)
        self.assertIn("lm(", script)
        self.assertTrue(pdf_path.exists())
        self.assertGreater(pdf_path.stat().st_size, 0)


if __name__ == "__main__":
    unittest.main()
