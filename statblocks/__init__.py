"""
Autor: George Silva Alves
Data: 14/03/2026
Descricao: Pacote principal do BGR.
"""

from .compat import ensure_distutils

ensure_distutils()

from .entrypoints import executar_app, obter_janela_principal

__all__ = [
    "executar_app",
    "obter_janela_principal",
]
