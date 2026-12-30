"""
Autor: George Silva Alves
Data: 21/03/2026
Descricao: Alias de compatibilidade para a janela principal legada do BGR.
"""

from __future__ import annotations

from statblocks.entrypoints import obter_janela_principal


MainWindow = obter_janela_principal()

__all__ = ["MainWindow"]
