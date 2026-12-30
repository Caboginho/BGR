"""
Autor: George Silva Alves
Data: 21/03/2026
Descricao: Entry point legado mantido como compatibilidade para o BGR canonico.
"""

from __future__ import annotations

from statblocks.entrypoints import executar_app


def main() -> int:
    """Executa a aplicacao principal mantendo compatibilidade com chamadas antigas."""
    return executar_app()


if __name__ == "__main__":
    raise SystemExit(main())
