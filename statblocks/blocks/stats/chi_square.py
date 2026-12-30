"""
Autor: George Silva Alves
Data: 15/03/2026
Descricao: Bloco para teste Qui-Quadrado.
"""

from __future__ import annotations

from statblocks.core.base_block import BaseBlock


class ChiSquareNode(BaseBlock):
    """No para teste qui-quadrado entre duas variaveis categoricas."""

    NODE_NAME = "Chi-Square"

    def __init__(self) -> None:
        super().__init__()
        self.add_input("data")
        self.add_output("result")
        self.add_combo_menu("x", "X Column", items=[""], tab="Parameters")
        self.add_combo_menu("y", "Y Column", items=[""], tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        """Gera o codigo R para teste qui-quadrado."""
        data_var = inputs.get("data")
        if not data_var:
            raise ValueError("Chi-Square sem entrada: data")
        x = self.exigir_texto("x", "X Column")
        y = self.exigir_texto("y", "Y Column")
        out_var = outputs.get("result", "result")
        return (
            f"{out_var} <- chisq.test(table({data_var}$`{x}`, {data_var}$`{y}`))\n"
            f"print({out_var})"
        )
