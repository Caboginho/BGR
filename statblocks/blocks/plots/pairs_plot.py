"""
Autor: George Silva Alves
Data: 15/03/2026
Descricao: Bloco para grafico de pares (multidimensional).
"""

from __future__ import annotations

from statblocks.core.base_block import PlotBlock


class PairsPlotNode(PlotBlock):
    """No para grafico de pares (pairs)."""

    NODE_NAME = "Pairs Plot"

    def __init__(self) -> None:
        super().__init__()
        self.add_input("data")
        self.add_output("plot")
        # Colunas numericas separadas por virgula.
        self.add_text_input("columns", "Columns (optional)", tab="Parameters")
        self.add_text_input("main", "Title", text="\"\"", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        """Gera o codigo R para grafico de pares."""
        data_var = inputs.get("data")
        if not data_var:
            raise ValueError("Pairs Plot sem entrada: data")

        cols_raw = self.get_texto("columns")
        main = self.get_texto("main")
        extra = f", main={main}" if main else ""

        if cols_raw:
            cols = [c.strip() for c in cols_raw.split(",") if c.strip()]
            cols_r = ", ".join(f"\"{c}\"" for c in cols)
            return f"pairs({data_var}[, c({cols_r})]{extra})"

        # Se nao especificar colunas, usa todas as numericas.
        return (
            f"num_cols <- sapply({data_var}, is.numeric)\n"
            f"pairs({data_var}[, num_cols]{extra})"
        )
