"""
Autor: George Silva Alves
Data: 15/03/2026
Descricao: Sugestor de pipelines completos por objetivo (secao 2.6).
"""

from __future__ import annotations

from .suggestion_engine import SuggestionEngine


class PipelineSuggester:
    """Camada dedicada para gerar fluxos completos sugeridos."""

    def __init__(self) -> None:
        self._engine = SuggestionEngine()

    def suggest(self, objetivo: str, perfil: dict | None = None) -> list[str]:
        """Retorna lista de pipelines sugeridos para o objetivo informado."""
        return self._engine.sugerir_pipeline_por_objetivo(objetivo, perfil)
