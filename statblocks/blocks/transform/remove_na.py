"""
Autor: George Silva Alves
Data: 14/03/2026
Descricao: Bloco para remover linhas com valores NA.
"""

from __future__ import annotations

from statblocks.core.base_block import BaseBlock


class RemoveNANode(BaseBlock):
    """No para remover linhas com NA."""

    NODE_NAME = "Remove NA"

    def __init__(self) -> None:
        super().__init__()
        self.add_input("data")
        self.add_output("data")
        self.add_text_input(
            "columns",
            "Columns (optional)",
            tab="Parameters",
        )

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        """Gera o codigo R para remover NA."""
        data_var = inputs.get("data")
        if not data_var:
            raise ValueError("Remove NA sem entrada: data")
        cols_raw = self.get_texto("columns")
        out_var = outputs.get("data", "data")
        if cols_raw:
            cols = [c.strip() for c in cols_raw.split(",") if c.strip()]
            cols_r = ", ".join(f"\"{c}\"" for c in cols)
            return (
                f"{out_var} <- {data_var}[complete.cases({data_var}[, c({cols_r})]), ]"
            )
        return f"{out_var} <- na.omit({data_var})"
