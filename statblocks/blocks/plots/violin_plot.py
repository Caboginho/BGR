"""
Autor: George Silva Alves
Data: 15/03/2026
Descricao: Bloco para grafico de violino.
"""

from __future__ import annotations

from statblocks.core.base_block import PlotBlock


class ViolinPlotNode(PlotBlock):
    """No para grafico de violino."""

    NODE_NAME = "Violin Plot"

    def __init__(self) -> None:
        super().__init__()
        self.add_input("data")
        self.add_output("plot")
        self.add_combo_menu("x", "X Column", items=[""], tab="Parameters")
        self.add_combo_menu("y", "Y Column", items=[""], tab="Parameters")
        self.add_text_input("fill", "Fill (optional)", text="\"lightblue\"", tab="Parameters")
        self.add_text_input("main", "Title", text="\"\"", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        """Gera o codigo R para grafico de violino."""
        data_var = inputs.get("data")
        if not data_var:
            raise ValueError("Violin Plot sem entrada: data")
        x = self.exigir_texto("x", "X Column")
        y = self.exigir_texto("y", "Y Column")
        fill = self.get_texto("fill")
        main = self.get_texto("main")
        fill_arg = f"fill={fill}" if fill else ""
        main_arg = f", title={main}" if main else ""
        return (
            f"suppressWarnings(suppressPackageStartupMessages(library(ggplot2)))\n"
            f"p <- ggplot({data_var}, aes(x=`{x}`, y=`{y}`)) + "
            f"geom_violin({fill_arg}) + "
            f"theme_minimal() + labs(x=\"{x}\", y=\"{y}\"{main_arg})\n"
            "print(p)"
        )
