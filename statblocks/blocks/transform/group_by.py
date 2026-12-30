"""
Autor: George Silva Alves
Data: 14/03/2026
Descricao: Bloco para agrupar dados por colunas.
"""

from __future__ import annotations

from statblocks.core.base_block import BaseBlock


class GroupByNode(BaseBlock):
    """No para agrupar dados (dplyr::group_by)."""

    NODE_NAME = "Group By"

    def __init__(self) -> None:
        super().__init__()
        self.add_input("data")
        self.add_output("data")
        self.add_text_input(
            "columns",
            "Group Columns (comma separated)",
            tab="Parameters",
        )

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        """Gera o codigo R para group_by."""
        data_var = inputs.get("data")
        if not data_var:
            raise ValueError("Group By sem entrada: data")
        cols_raw = self.exigir_texto("columns", "Group Columns")
        cols = [c.strip() for c in cols_raw.split(",") if c.strip()]
        if not cols:
            raise ValueError("Group By sem colunas validas.")
        cols_r = ", ".join(cols)
        out_var = outputs.get("data", "data")
        return f"suppressPackageStartupMessages(library(dplyr))\n{out_var} <- dplyr::group_by({data_var}, {cols_r})"
