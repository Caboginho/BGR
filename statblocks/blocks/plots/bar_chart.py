"""
Autor: George Silva Alves
Data: 14/03/2026
Descricao: Bloco para grafico de barras.
"""

from __future__ import annotations

from statblocks.core.base_block import PlotBlock


class BarChartNode(PlotBlock):
    """No para grafico de barras."""

    NODE_NAME = "Bar Chart"

    def __init__(self) -> None:
        super().__init__()
        self.add_input("data")
        self.add_output("plot")
        # Usa combo para permitir escolha de colunas do dataset.
        self.add_combo_menu("x", "X Column", items=[""], tab="Parameters")
        self.add_combo_menu("y", "Y Column (optional)", items=[""], tab="Parameters")
        self.add_text_input("col", "Color", text="\"steelblue\"", tab="Parameters")
        self.add_text_input("main", "Title", text="\"\"", tab="Parameters")
        self.add_text_input("xlab", "X Label", text="\"\"", tab="Parameters")
        self.add_text_input("ylab", "Y Label", text="\"\"", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        """Gera o codigo R para grafico de barras."""
        data_var = inputs.get("data")
        if not data_var:
            raise ValueError("Bar Chart sem entrada: data")
        x = self.exigir_texto("x", "X Column")
        y = self.get_texto("y")
        extra_args: list[str] = []
        for arg in ["col", "main", "xlab", "ylab"]:
            valor = self.get_texto(arg)
            if valor:
                extra_args.append(f"{arg}={valor}")
        extra = ", " + ", ".join(extra_args) if extra_args else ""
        if y:
            return f"barplot({data_var}${y}, names.arg={data_var}${x}{extra})"
        return f"barplot(table({data_var}${x}){extra})"
