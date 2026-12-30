"""
Autor: George Silva Alves
Data: 24/03/2026
Descricao: Testes de regressao para contexto de dados e transformacoes do BGR.
"""

from __future__ import annotations

import os
import unittest

import networkx as nx

from PySide6.QtWidgets import QApplication

from statblocks.blocks.transform.mutate import MutateNode
from statblocks.blocks.transform.pivot_longer import PivotLongerNode
from statblocks.blocks.transform.select_columns import SelectColumnsNode
from statblocks.services.data_context_service import DataContextService


os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")


class _DummyWindow:
    pass


class TestDataContextService(unittest.TestCase):
    """Garante regressao minima das heuristicas de contexto tabular."""

    @classmethod
    def setUpClass(cls) -> None:
        cls._app = QApplication.instance() or QApplication([])

    def setUp(self) -> None:
        self.service = DataContextService(_DummyWindow())

    def test_extrair_colunas_mutate_com_expressoes_aninhadas(self) -> None:
        expr = "media = mean(valor, na.rm=TRUE), score = ifelse(valor > 0, valor, 0)"
        self.assertEqual(
            self.service.extrair_colunas_mutate(expr),
            ["media", "score"],
        )

    def test_aplicar_transformacoes_ao_contexto_encadeado(self) -> None:
        select_node = SelectColumnsNode()
        select_node.set_property("columns", "coluna_a, coluna_b", push_undo=False)

        mutate_node = MutateNode()
        mutate_node.set_property(
            "expression",
            "media_valor = mean(coluna_a, na.rm=TRUE), score = coluna_b * 2",
            push_undo=False,
        )

        pivot_node = PivotLongerNode()
        pivot_node.set_property("names_to", '"variavel"', push_undo=False)
        pivot_node.set_property("values_to", '"valor"', push_undo=False)

        dag = nx.DiGraph()
        dag.add_edges_from(
            [
                (select_node, mutate_node),
                (mutate_node, pivot_node),
            ]
        )

        numericas, categoricas, todas = self.service.aplicar_transformacoes_ao_contexto(
            pivot_node,
            dag,
            numericas=["coluna_a", "coluna_b"],
            categoricas=["categoria"],
            todas=["coluna_a", "coluna_b", "categoria"],
        )

        self.assertEqual(todas, ["coluna_a", "coluna_b", "media_valor", "score", "variavel", "valor"])
        self.assertEqual(numericas, ["coluna_a", "coluna_b", "media_valor", "score", "valor"])
        self.assertEqual(categoricas, ["variavel"])


if __name__ == "__main__":
    unittest.main()
