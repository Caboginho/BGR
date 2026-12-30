"""
Autor: George Silva Alves
Data: 14/03/2026
Descricao: Bloco para grafico de linha.
"""

from __future__ import annotations

from statblocks.core.base_block import PlotBlock


class LinePlotNode(PlotBlock):
    """No para grafico de linha."""

    NODE_NAME = "Line Plot"

    def __init__(self) -> None:
        super().__init__()
        self.add_input("data")
        self.add_output("plot")
        # Usa combo para permitir escolha de colunas do dataset.
        self.add_combo_menu("x", "X Column", items=[""], tab="Parameters")
        self.add_combo_menu("y", "Y Column", items=[""], tab="Parameters")
        self.add_text_input("col", "Color", text="\"blue\"", tab="Parameters")
        self.add_text_input("lwd", "Line Width", text="2", tab="Parameters")
        self.add_text_input("main", "Title", text="\"\"", tab="Parameters")
        self.add_text_input("xlab", "X Label", text="\"\"", tab="Parameters")
        self.add_text_input("ylab", "Y Label", text="\"\"", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        """Gera o codigo R para grafico de linha."""
        data_var = inputs.get("data")
        if not data_var:
            raise ValueError("Line Plot sem entrada: data")
        x = self.exigir_texto("x", "X Column")
        y = self.exigir_texto("y", "Y Column")
        extra_args: list[str] = []
        for arg in ["col", "lwd", "main", "xlab", "ylab"]:
            valor = self.get_texto(arg)
            if valor:
                extra_args.append(f"{arg}={valor}")
        extra = ", " + ", ".join(extra_args) if extra_args else ""
        return f"plot({data_var}${x}, {data_var}${y}, type=\"l\"{extra})"
