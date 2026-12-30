"""
Autor: George Silva Alves
Data: 15/03/2026
Descricao: Bloco para carregar dados JSON de uma API.
"""

from __future__ import annotations

from statblocks.core.base_block import BaseBlock


class LoadAPINode(BaseBlock):
    """No de importacao via API JSON."""

    NODE_NAME = "Load API (JSON)"
    IS_TABLE_INPUT = True

    def __init__(self) -> None:
        super().__init__()
        self.add_output("data")
        self.add_text_input("url", "API URL", tab="Parameters")
        self.add_text_input("flatten", "Flatten", text="TRUE", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        """Gera o codigo R para ler JSON via URL."""
        url = self.exigir_texto("url", "API URL")
        flatten = self.get_texto("flatten") or "TRUE"
        data_var = outputs.get("data", "data")
        return f'{data_var} <- jsonlite::fromJSON("{url}", flatten={flatten})'
