"""
Autor: George Silva Alves
Data: 14/03/2026
Descricao: Testes basicos do PipelineManager.
"""

import unittest


class TestPipelineImports(unittest.TestCase):
    """Testes minimos de importacao."""

    def test_import_pipeline_manager(self) -> None:
        from statblocks.pipeline.pipeline_manager import PipelineManager

        self.assertIsNotNone(PipelineManager)


if __name__ == "__main__":
    unittest.main()
