"""
Autor: George Silva Alves
Data: 14/03/2026
Descricao: Teste basico do modulo de execucao R.
"""

import unittest


class TestREngineImports(unittest.TestCase):
    """Garante que o runner R importa corretamente."""

    def test_import_r_runner(self) -> None:
        from statblocks.execution import r_runner

        self.assertIsNotNone(r_runner)


if __name__ == "__main__":
    unittest.main()
