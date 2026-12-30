"""
Autor: George Silva Alves
Data: 14/03/2026
Descricao: Bloco para join entre duas tabelas.
"""

from __future__ import annotations

from statblocks.core.base_block import BaseBlock


class JoinNode(BaseBlock):
    """No para join entre duas tabelas."""

    NODE_NAME = "Join"

    def __init__(self) -> None:
        super().__init__()
        self.add_input("left")
        self.add_input("right")
        self.add_output("data")
        self.add_text_input("by", "By Columns (comma separated)", tab="Parameters")
        self.add_text_input("how", "Join Type (inner, left, right, full)", text="inner", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        """Gera o codigo R para join."""
        left = inputs.get("left")
        right = inputs.get("right")
        if not left or not right:
            raise ValueError("Join precisa de entradas left e right.")

        join_type = (self.get_texto("how") or "inner").lower()
        join_map = {
            "inner": "inner_join",
            "left": "left_join",
            "right": "right_join",
            "full": "full_join",
        }
        join_fn = join_map.get(join_type, "inner_join")

        by_raw = self.get_texto("by")
        if by_raw:
            cols = [c.strip() for c in by_raw.split(",") if c.strip()]
            by_r = ", ".join(f"\"{c}\"" for c in cols)
            by_arg = f"by=c({by_r})"
        else:
            by_arg = "by=NULL"

        out_var = outputs.get("data", "data")
        return f"suppressPackageStartupMessages(library(dplyr))\n{out_var} <- dplyr::{join_fn}({left}, {right}, {by_arg})"
