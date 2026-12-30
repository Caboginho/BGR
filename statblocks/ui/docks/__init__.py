"""
Autor: George Silva Alves
Data: 21/03/2026
Descricao: Subpacote de docks e paineis especializados do BGR.
"""

from .blocks_dock import BlocksDockManager
from .help_dock import HelpDockManager
from .pipeline_dock import PipelineDockManager
from .properties_dock import PropertiesDockManager
from .results_dock import ResultsDockManager

__all__ = [
    "BlocksDockManager",
    "HelpDockManager",
    "PipelineDockManager",
    "PropertiesDockManager",
    "ResultsDockManager",
]
