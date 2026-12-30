"""
Autor: George Silva Alves
Data: 22/03/2026
Descricao: Launcher canonico do BGR. A implementacao principal da janela foi movida para statblocks/ui/main_window.py.
"""

from __future__ import annotations

from statblocks.compat import ensure_distutils

ensure_distutils()

from statblocks.ui.main_window import StatBlocksMainWindow, main

__all__ = ["StatBlocksMainWindow", "main"]

if __name__ == "__main__":
    main()
