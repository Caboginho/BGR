"""
Autor: George Silva Alves
Data: 24/03/2026
Descricao: API canonica do pipeline e camada de compatibilidade.
"""

from __future__ import annotations

from statblocks.execution.code_generator import gerar_script_r as generate_r_script
from statblocks.pipeline.dag_builder import (
    Edge,
    atribuir_variaveis_saida,
    coletar_arestas,
    ordenar_topologicamente,
    resolver_entradas,
)
from statblocks.pipeline.pipeline_manager import PipelineManager

__all__ = [
    "Edge",
    "PipelineManager",
    "generate_r_script",
    "atribuir_variaveis_saida",
    "coletar_arestas",
    "ordenar_topologicamente",
    "resolver_entradas",
]
