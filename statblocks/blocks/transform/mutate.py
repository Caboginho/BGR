"""
Autor: George Silva Alves
Data: 14/03/2026
Descricao: Bloco para criar/transformar colunas (mutate).
"""

from __future__ import annotations

from statblocks.core.base_block import BaseBlock


class MutateNode(BaseBlock):
    """No de mutate (dplyr)."""

    NODE_NAME = "Mutate"

    def __init__(self) -> None:
        super().__init__()
        self.add_input("data")
        self.add_output("data")
        self.add_text_input(
            "expression",
            "Mutate Expression",
            tab="Parameters",
        )

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        """Gera o codigo R para mutate."""
        data_var = inputs.get("data")
        if not data_var:
            raise ValueError("Mutate sem entrada: data")
        expr = self.exigir_texto("expression", "Mutate Expression")
        out_var = outputs.get("data", "data")
        return f"suppressPackageStartupMessages(library(dplyr))\n{out_var} <- dplyr::mutate({data_var}, {expr})"
