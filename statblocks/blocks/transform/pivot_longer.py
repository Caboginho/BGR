"""
Autor: George Silva Alves
Data: 14/03/2026
Descricao: Bloco para pivotar dados para formato longo.
"""

from __future__ import annotations

from statblocks.core.base_block import BaseBlock


class PivotLongerNode(BaseBlock):
    """No para pivot_longer (tidyr)."""

    NODE_NAME = "Pivot Longer"

    def __init__(self) -> None:
        super().__init__()
        self.add_input("data")
        self.add_output("data")
        self.add_text_input("columns", "Columns (comma separated)", tab="Parameters")
        self.add_text_input("names_to", "Names To", text="\"name\"", tab="Parameters")
        self.add_text_input("values_to", "Values To", text="\"value\"", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        """Gera o codigo R para pivot_longer."""
        data_var = inputs.get("data")
        if not data_var:
            raise ValueError("Pivot Longer sem entrada: data")
        cols_raw = self.exigir_texto("columns", "Columns")
        cols = [c.strip() for c in cols_raw.split(",") if c.strip()]
        if not cols:
            raise ValueError("Pivot Longer sem colunas validas.")
        cols_r = ", ".join(f"\"{c}\"" for c in cols)
        names_to = self.get_texto("names_to") or "\"name\""
        values_to = self.get_texto("values_to") or "\"value\""
        out_var = outputs.get("data", "data")
        return (
            "suppressPackageStartupMessages(library(tidyr))\n"
            f"{out_var} <- tidyr::pivot_longer({data_var}, cols=c({cols_r}), "
            f"names_to={names_to}, values_to={values_to})"
        )
