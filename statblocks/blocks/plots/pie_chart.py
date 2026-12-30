"""
Autor: George Silva Alves
Data: 15/03/2026
Descricao: Bloco para grafico de pizza.
"""

from __future__ import annotations

from statblocks.core.base_block import PlotBlock


class PieChartNode(PlotBlock):
    """No para grafico de pizza (categorias)."""

    NODE_NAME = "Pie Chart"

    def __init__(self) -> None:
        super().__init__()
        self.add_input("data")
        self.add_output("plot")
        # Coluna de categorias.
        self.add_combo_menu("labels", "Labels Column", items=[""], tab="Parameters")
        # Coluna de valores (opcional).
        self.add_combo_menu("values", "Values Column (optional)", items=[""], tab="Parameters")
        # Titulo e cor.
        self.add_text_input("main", "Title", text="\"\"", tab="Parameters")
        self.add_text_input("col", "Color (optional)", text="\"lightblue\"", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        """Gera o codigo R para grafico de pizza."""
        data_var = inputs.get("data")
        if not data_var:
            raise ValueError("Pie Chart sem entrada: data")

        labels = self.get_texto("labels")
        values = self.get_texto("values")
        main = self.get_texto("main")
        col = self.get_texto("col")

        if not labels:
            raise ValueError("Pie Chart requer a coluna de labels.")

        extras = []
        if main:
            extras.append(f"main={main}")
        if col:
            extras.append(f"col={col}")
        extra_txt = ", " + ", ".join(extras) if extras else ""

        # Usa soma por categoria se houver coluna de valores.
        if values:
            return (
                f"pie(tapply({data_var}$`{values}`, {data_var}$`{labels}`, "
                f"sum, na.rm=TRUE){extra_txt})"
            )
        # Caso simples: tabela de frequencias.
        return f"pie(table({data_var}$`{labels}`){extra_txt})"
