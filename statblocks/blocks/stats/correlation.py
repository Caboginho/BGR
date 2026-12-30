"""
Autor: George Silva Alves
Data: 14/03/2026
Descricao: Bloco para matriz de correlacao.
"""

from __future__ import annotations

from statblocks.core.base_block import BaseBlock


class CorrelationNode(BaseBlock):
    """No para matriz de correlacao (cor)."""

    NODE_NAME = "Correlation"

    def __init__(self) -> None:
        super().__init__()
        self.add_input("data")
        self.add_output("result")
        self.add_text_input("columns", "Columns (optional)", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        """Gera o codigo R para correlacao."""
        data_var = inputs.get("data")
        if not data_var:
            raise ValueError("Correlation sem entrada: data")
        cols_raw = self.get_texto("columns")
        out_var = outputs.get("result", "result")
        if cols_raw:
            cols = [c.strip() for c in cols_raw.split(",") if c.strip()]
            if not cols:
                raise ValueError("Correlation sem colunas validas.")
            cols_r = ", ".join(f"\"{c}\"" for c in cols)
            return f"{out_var} <- cor({data_var}[, c({cols_r})], use=\"complete.obs\")\nprint({out_var})"
        return (
            f"num_cols <- sapply({data_var}, is.numeric)\n"
            f"{out_var} <- cor({data_var}[, num_cols], use=\"complete.obs\")\nprint({out_var})"
        )
