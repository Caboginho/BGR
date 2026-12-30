"""
Autor: George Silva Alves
Data: 14/03/2026
Descricao: Testes basicos de importacao dos blocos.
"""

import unittest


class TestBlockImports(unittest.TestCase):
    """Garante que os blocos principais importam."""

    def test_import_blocks(self) -> None:
        from statblocks.blocks.data.load_csv import LoadCSVNode
        from statblocks.blocks.plots.scatter_plot import ScatterPlotNode
        from statblocks.blocks.stats.linear_regression import LinearRegressionNode

        self.assertIsNotNone(LoadCSVNode)
        self.assertIsNotNone(ScatterPlotNode)
        self.assertIsNotNone(LinearRegressionNode)


if __name__ == "__main__":
    unittest.main()
