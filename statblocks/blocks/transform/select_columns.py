"""
Autor: George Silva Alves
Data: 14/03/2026
Descricao: Bloco para selecionar colunas especificas.
"""

from __future__ import annotations

from statblocks.core.base_block import BaseBlock


class SelectColumnsNode(BaseBlock):
    """No de selecao de colunas."""

    NODE_NAME = "Select Columns"

    def __init__(self) -> None:
        super().__init__()
        self.add_input("data")
        self.add_output("data")
        self.add_text_input(
            "columns",
            "Columns (comma separated)",
            tab="Parameters",
        )

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        """Gera o codigo R para selecionar colunas."""
        data_var = inputs.get("data")
        if not data_var:
            raise ValueError("Select Columns sem entrada: data")
        cols_raw = self.exigir_texto("columns", "Columns")
        cols = [c.strip() for c in cols_raw.split(",") if c.strip()]
        if not cols:
            raise ValueError("Select Columns sem colunas validas.")
        cols_r = ", ".join(f"\"{c}\"" for c in cols)
        out_var = outputs.get("data", "data")
        return f"{out_var} <- {data_var}[, c({cols_r}), drop=FALSE]"
