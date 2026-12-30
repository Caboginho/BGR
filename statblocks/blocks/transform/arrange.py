"""
Autor: George Silva Alves
Data: 14/03/2026
Descricao: Bloco para ordenar linhas (arrange).
"""

from __future__ import annotations

from statblocks.core.base_block import BaseBlock


class ArrangeNode(BaseBlock):
    """No de ordenacao (dplyr::arrange)."""

    NODE_NAME = "Arrange"

    def __init__(self) -> None:
        super().__init__()
        self.add_input("data")
        self.add_output("data")
        self.add_text_input(
            "columns",
            "Order Columns (ex: col1, desc(col2))",
            tab="Parameters",
        )

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        """Gera o codigo R para ordenar linhas."""
        data_var = inputs.get("data")
        if not data_var:
            raise ValueError("Arrange sem entrada: data")
        cols = self.exigir_texto("columns", "Order Columns")
        out_var = outputs.get("data", "data")
        return f"suppressPackageStartupMessages(library(dplyr))\n{out_var} <- dplyr::arrange({data_var}, {cols})"
