"""
Autor: George Silva Alves
Data: 15/03/2026
Descricao: Bloco para clustering K-means.
"""

from __future__ import annotations

from statblocks.core.base_block import BaseBlock


class KMeansNode(BaseBlock):
    """No para clustering K-means."""

    NODE_NAME = "K-Means"

    def __init__(self) -> None:
        super().__init__()
        self.add_input("data")
        self.add_output("result")
        self.add_text_input("columns", "Columns (numeric)", tab="Parameters")
        self.add_text_input("centers", "K (centers)", text="3", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        """Gera o codigo R para K-means."""
        data_var = inputs.get("data")
        if not data_var:
            raise ValueError("K-Means sem entrada: data")
        cols_raw = self.exigir_texto("columns", "Columns (numeric)")
        centers = self.get_texto("centers") or "3"
        cols = [c.strip() for c in cols_raw.split(",") if c.strip()]
        cols_r = ", ".join(f"\"{c}\"" for c in cols)
        out_var = outputs.get("result", "result")
        return (
            f"km_data <- {data_var}[, c({cols_r})]\n"
            f"{out_var} <- kmeans(km_data, centers={centers})\n"
            f"print({out_var})"
        )
