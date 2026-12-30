"""
Autor: George Silva Alves
Data: 24/03/2026
Descricao: Testes de regressao para cache e invalidacao de artefatos de execucao.
"""

from __future__ import annotations

import tempfile
import unittest

from pathlib import Path

from statblocks.services.execution_artifact_service import ExecutionArtifactService


class _DummyStatusBar:
    def showMessage(self, _msg: str) -> None:
        return


class _DummyWindow:
    def __init__(self) -> None:
        self._execution_cache = {}
        self._plot_output_map = {"a": Path("plot.png")}
        self._table_output_map = {"b": Path("table.csv")}
        self._stats_output_map = {"c": Path("stats.txt")}
        self.script_view = type("ScriptView", (), {"setPlainText": lambda self, txt: None})()
        self._is_active = False

    def _tr(self, key: str) -> str:
        return key

    def _set_active(self, value: bool) -> None:
        self._is_active = value

    def _apply_pipeline_visual_state(self, _state: str) -> None:
        return

    def statusBar(self):
        return _DummyStatusBar()


class TestExecutionArtifactService(unittest.TestCase):
    """Garante invalidacao basica do estado de artefatos."""

    def test_invalidar_mapas_ativos_limpa_contexto(self) -> None:
        dummy = _DummyWindow()
        service = ExecutionArtifactService(dummy)
        service.invalidar_mapas_ativos()
        self.assertEqual(dummy._plot_output_map, {})
        self.assertEqual(dummy._table_output_map, {})
        self.assertEqual(dummy._stats_output_map, {})

    def test_reusar_cache_execucao_remove_entrada_quando_artefato_falta(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp) / "output"
            output.mkdir()
            dummy = _DummyWindow()
            service = ExecutionArtifactService(dummy)
            service._cache_path = output / "execution_cache.json"
            missing = output / "nao_existe.png"
            dummy._execution_cache = {
                "abc": {"plot_map": {"1": str(missing)}, "table_map": {}, "stats_map": {}}
            }
            reused = service.reusar_cache_execucao("abc", "script", lambda: None)
            self.assertFalse(reused)
            self.assertEqual(dummy._execution_cache, {})


if __name__ == "__main__":
    unittest.main()
