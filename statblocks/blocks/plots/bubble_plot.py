"""
Autor: George Silva Alves
Data: 15/03/2026
Descricao: Bloco para grafico de bolhas (multidimensional).
"""

from __future__ import annotations

from statblocks.core.base_block import PlotBlock


class BubblePlotNode(PlotBlock):
    """No para grafico de bolhas (x, y, tamanho)."""

    NODE_NAME = "Bubble Plot"

    def __init__(self) -> None:
        super().__init__()
        self.add_input("data")
        self.add_output("plot")
        self.add_combo_menu("x", "X Column", items=[""], tab="Parameters")
        self.add_combo_menu("y", "Y Column", items=[""], tab="Parameters")
        # Tamanho da bolha (opcional).
        self.add_combo_menu("size", "Size Column (optional)", items=[""], tab="Parameters")
        # Cor fixa ou expressao R (opcional).
        self.add_text_input("col", "Color (optional)", text="\"lightblue\"", tab="Parameters")
        # Titulo e escala.
        self.add_text_input("main", "Title", text="\"\"", tab="Parameters")
        self.add_text_input("scale", "Scale (optional)", text="0.35", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        """Gera o codigo R para grafico de bolhas."""
        data_var = inputs.get("data")
        if not data_var:
            raise ValueError("Bubble Plot sem entrada: data")

        x = self.exigir_texto("x", "X Column")
        y = self.exigir_texto("y", "Y Column")
        size = self.get_texto("size")
        col = self.get_texto("col") or "\"lightblue\""
        main = self.get_texto("main")
        scale = self.get_texto("scale") or "0.35"

        extras = []
        if main:
            extras.append(f"main={main}")
        extras.append(f"xlab=\"{x}\"")
        extras.append(f"ylab=\"{y}\"")
        extra_txt = ", " + ", ".join(extras) if extras else ""

        # Define o tamanho das bolhas.
        if size:
            circles = f"sqrt({data_var}$`{size}`)"
        else:
            circles = "rep(1, nrow(" + data_var + "))"

        return (
            f"symbols({data_var}$`{x}`, {data_var}$`{y}`, circles={circles}, "
            f"inches={scale}, bg={col}, fg={col}{extra_txt})"
        )
