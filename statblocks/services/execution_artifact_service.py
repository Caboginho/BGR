"""
Autor: George Silva Alves
Data: 24/03/2026
Descricao: Gerencia cache e artefatos de execucao do pipeline.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path


class ExecutionArtifactService:
    """Centraliza cache e reutilizacao de artefatos de execucao."""

    def __init__(self, window) -> None:
        self._window = window
        self._cache_path = Path("output") / "execution_cache.json"

    def r_png_device_cmd(self, output_path: Path) -> str:
        """Monta comando R para PNG em alta resolucao."""
        return (
            f'png("{output_path.as_posix()}", '
            'width=2400, height=1600, res=220, bg="white")'
        )

    def hash_script(self, prefixo: str, script: str) -> str:
        """Cria assinatura deterministica para cache de execucao."""
        return hashlib.sha256(f"{prefixo}\n{script}".encode("utf-8")).hexdigest()

    def artefatos_existem(self, paths: list[Path]) -> bool:
        """Confere se todos os artefatos esperados ainda existem."""
        return all(path.exists() for path in paths)

    def carregar_cache_execucao_disco(self) -> None:
        """Carrega cache de execucao salvo em disco."""
        w = self._window
        try:
            if not self._cache_path.exists():
                return
            data = json.loads(self._cache_path.read_text(encoding="utf-8"))
            if isinstance(data, dict):
                w._execution_cache = data
        except Exception:
            w._execution_cache = {}

    def persistir_cache_execucao_disco(self) -> None:
        """Persiste cache de execucao em disco para reutilizacao futura."""
        w = self._window
        try:
            self._cache_path.parent.mkdir(parents=True, exist_ok=True)
            self._cache_path.write_text(
                json.dumps(w._execution_cache, ensure_ascii=False, indent=2),
                encoding="utf-8",
            )
        except Exception:
            return

    def resetar_cache_execucao(self) -> None:
        """Limpa o cache de execucao em memoria e em disco."""
        w = self._window
        w._execution_cache = {}
        self.invalidar_mapas_ativos()
        self.persistir_cache_execucao_disco()

    def invalidar_mapas_ativos(self) -> None:
        """Descarta mapas de artefatos atuais quando o pipeline volta a ficar invalido."""
        w = self._window
        w._plot_output_map = {}
        w._table_output_map = {}
        w._stats_output_map = {}

    def reusar_cache_execucao(self, cache_key: str, script_text: str, on_finish) -> bool:
        """Reutiliza artefatos de uma execucao anterior quando possivel."""
        w = self._window
        cache = w._execution_cache.get(cache_key)
        if not cache:
            return False

        plot_map = {
            node_id: Path(path_txt)
            for node_id, path_txt in (cache.get("plot_map") or {}).items()
        }
        table_map = {
            node_id: Path(path_txt)
            for node_id, path_txt in (cache.get("table_map") or {}).items()
        }
        stats_map = {
            node_id: Path(path_txt)
            for node_id, path_txt in (cache.get("stats_map") or {}).items()
        }
        paths = list(plot_map.values()) + list(table_map.values()) + list(stats_map.values())
        if not self.artefatos_existem(paths):
            w._execution_cache.pop(cache_key, None)
            self.persistir_cache_execucao_disco()
            return False

        w._plot_output_map = plot_map
        w._table_output_map = table_map
        w._stats_output_map = stats_map
        w.script_view.setPlainText(script_text)
        w._set_active(True)
        w._apply_pipeline_visual_state("active")
        w.statusBar().showMessage(w._tr("cache_reused"))
        on_finish()
        return True

    def salvar_cache_execucao(
        self,
        cache_key: str,
        plot_map: dict[str, Path],
        table_map: dict[str, Path],
        stats_map: dict[str, Path],
    ) -> None:
        """Registra os artefatos gerados para reutilizacao posterior."""
        w = self._window
        w._execution_cache[cache_key] = {
            "plot_map": {node_id: str(path) for node_id, path in plot_map.items()},
            "table_map": {node_id: str(path) for node_id, path in table_map.items()},
            "stats_map": {node_id: str(path) for node_id, path in stats_map.items()},
        }
        self.persistir_cache_execucao_disco()
