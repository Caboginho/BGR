"""
Autor: George Silva Alves
Data: 14/03/2026
Descricao: Bloco de estatisticas descritivas.
"""

from __future__ import annotations

from statblocks.core.base_block import BaseBlock


class DescriptiveStatsNode(BaseBlock):
    """No para estatisticas descritivas (summary)."""

    NODE_NAME = "Descriptive Stats"

    def __init__(self) -> None:
        super().__init__()
        self.add_input("data")
        self.add_output("result")
        # Usa combo para permitir escolha de colunas do dataset.
        self.add_combo_menu("column", "Column (optional)", items=[""], tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        """Gera o codigo R para summary."""
        data_var = inputs.get("data")
        if not data_var:
            raise ValueError("Descriptive Stats sem entrada: data")
        col = self.get_texto("column")
        out_var = outputs.get("result", "result")
        if col:
            return f"{out_var} <- summary({data_var}${col})\nprint({out_var})"
        return f"{out_var} <- summary({data_var})\nprint({out_var})"
