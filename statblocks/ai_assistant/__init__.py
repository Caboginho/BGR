"""
Autor: George Silva Alves
Data: 15/03/2026
Descricao: Modulos iniciais do assistente inteligente (fase 2.6).
"""

from .suggestion_engine import SuggestionEngine
from .data_profiler import DataProfiler
from .pipeline_suggester import PipelineSuggester
from .stats_explainer import StatsExplainer

__all__ = [
    "SuggestionEngine",
    "DataProfiler",
    "PipelineSuggester",
    "StatsExplainer",
]
