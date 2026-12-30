"""
Autor: George Silva Alves
Data: 14/03/2026
Descricao: Bloco para mapa de calor.
"""

from __future__ import annotations

from statblocks.core.base_block import PlotBlock


class HeatmapNode(PlotBlock):
    """No para heatmap."""

    NODE_NAME = "Heatmap"

    def __init__(self) -> None:
        super().__init__()
        self.add_input("data")
        self.add_output("plot")
        self.add_text_input("columns", "Columns (optional)", tab="Parameters")
        self.add_text_input("main", "Title", text="\"\"", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        """Gera o codigo R para heatmap."""
        data_var = inputs.get("data")
        if not data_var:
            raise ValueError("Heatmap sem entrada: data")
        cols_raw = self.get_texto("columns")
        main = self.get_texto("main")
        extra = f", main={main}" if main else ""
        if cols_raw:
            cols = [c.strip() for c in cols_raw.split(",") if c.strip()]
            cols_r = ", ".join(f"\"{c}\"" for c in cols)
            return f"heatmap(as.matrix({data_var}[, c({cols_r})]){extra})"
        return (
            f"num_cols <- sapply({data_var}, is.numeric)\n"
            f"heatmap(as.matrix({data_var}[, num_cols]){extra})"
        )
