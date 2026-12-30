"""
Autor: George Silva Alves
Data: 14/03/2026
Descricao: Bloco para pivotar dados para formato largo.
"""

from __future__ import annotations

from statblocks.core.base_block import BaseBlock


class PivotWiderNode(BaseBlock):
    """No para pivot_wider (tidyr)."""

    NODE_NAME = "Pivot Wider"

    def __init__(self) -> None:
        super().__init__()
        self.add_input("data")
        self.add_output("data")
        self.add_text_input("names_from", "Names From", tab="Parameters")
        self.add_text_input("values_from", "Values From", tab="Parameters")
        # Em casos com chaves duplicadas, evita list-columns no resultado.
        self.add_text_input("values_fn", "Values Fn", text="dplyr::first", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        """Gera o codigo R para pivot_wider."""
        data_var = inputs.get("data")
        if not data_var:
            raise ValueError("Pivot Wider sem entrada: data")
        names_from = self.exigir_texto("names_from", "Names From")
        values_from = self.exigir_texto("values_from", "Values From")
        values_fn = (self.get_texto("values_fn") or "").strip()
        out_var = outputs.get("data", "data")
        extra_values_fn = f", values_fn={values_fn}" if values_fn else ""
        return (
            "suppressPackageStartupMessages(library(tidyr))\n"
            f"{out_var} <- tidyr::pivot_wider({data_var}, "
            f"names_from={names_from}, values_from={values_from}{extra_values_fn})"
        )
