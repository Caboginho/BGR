"""
Autor: George Silva Alves
Data: 14/03/2026
Descricao: Alias do bloco de leitura XLSX com nome amigavel.
"""

from __future__ import annotations

from statblocks.blocks.data.load_xlsx import LoadXLSXNode


class LoadExcelNode(LoadXLSXNode):
    """No de importacao Excel (alias de LoadXLSX)."""

    NODE_NAME = "Load Excel"
