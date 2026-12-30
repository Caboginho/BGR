"""
Autor: George Silva Alves
Data: 15/03/2026
Descricao: Interpretador didatico de resultados estatisticos (secao 2.6).
"""

from __future__ import annotations

from .suggestion_engine import SuggestionEngine


class StatsExplainer:
    """Interpreta logs estatisticos para linguagem amigavel."""

    def __init__(self) -> None:
        self._engine = SuggestionEngine()

    def explain(self, logs_texto: str) -> str:
        """Retorna explicacao baseada em p-values detectados."""
        return self._engine.explicar_resultados_estatisticos(logs_texto)
