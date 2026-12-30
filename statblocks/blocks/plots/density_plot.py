"""
Autor: George Silva Alves
Data: 15/03/2026
Descricao: Bloco para grafico de densidade.
"""

from __future__ import annotations

from statblocks.core.base_block import PlotBlock


class DensityPlotNode(PlotBlock):
    """No para grafico de densidade."""

    NODE_NAME = "Density Plot"

    def __init__(self) -> None:
        super().__init__()
        self.add_input("data")
        self.add_output("plot")
        self.add_combo_menu("x", "X Column", items=[""], tab="Parameters")
        self.add_combo_menu("group", "Group (optional)", items=[""], tab="Parameters")
        self.add_text_input("col", "Color (optional)", text="\"steelblue\"", tab="Parameters")
        self.add_text_input("main", "Title", text="\"\"", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        """Gera o codigo R para grafico de densidade."""
        data_var = inputs.get("data")
        if not data_var:
            raise ValueError("Density Plot sem entrada: data")
        x = self.exigir_texto("x", "X Column")
        group = self.get_texto("group")
        col = self.get_texto("col")
        main = self.get_texto("main")
        main_arg = f", title={main}" if main else ""

        if group:
            return (
                f"suppressWarnings(suppressPackageStartupMessages(library(ggplot2)))\n"
                f"p <- ggplot({data_var}, aes(x=`{x}`, color=`{group}`)) + "
                f"geom_density() + theme_minimal() + "
                f"labs(x=\"{x}\", y=\"density\"{main_arg})\n"
                "print(p)"
            )

        col_arg = f", color={col}" if col else ""
        return (
            f"suppressWarnings(suppressPackageStartupMessages(library(ggplot2)))\n"
            f"p <- ggplot({data_var}, aes(x=`{x}`)) + "
            f"geom_density({col_arg}) + theme_minimal() + "
            f"labs(x=\"{x}\", y=\"density\"{main_arg})\n"
            "print(p)"
        )
