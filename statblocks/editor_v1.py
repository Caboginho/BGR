"""
Autor: George Silva Alves
Data: 21/03/2026
Descricao: Alias de compatibilidade para o editor legado, apontando para a janela principal atual.
"""

from __future__ import annotations

from statblocks.entrypoints import obter_janela_principal


EditorV1 = obter_janela_principal()

__all__ = ["EditorV1"]
