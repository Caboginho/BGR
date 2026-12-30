"""
Autor: George Silva Alves
Data: 14/03/2026
Descricao: Bloco para teste t.
"""

from __future__ import annotations

from statblocks.core.base_block import BaseBlock


class TTestNode(BaseBlock):
    """No para teste t (t.test)."""

    NODE_NAME = "T-Test"

    def __init__(self) -> None:
        super().__init__()
        self.add_input("data")
        self.add_output("result")
        self.add_text_input(
            "formula",
            "Formula (ex: y ~ group)",
            tab="Parameters",
        )

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        """Gera o codigo R para t.test."""
        data_var = inputs.get("data")
        if not data_var:
            raise ValueError("T-Test sem entrada: data")
        formula = self.exigir_texto("formula", "Formula")
        out_var = outputs.get("result", "result")
        return f"{out_var} <- t.test({formula}, data={data_var})\nprint({out_var})"
