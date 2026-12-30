"""
Autor: George Silva Alves
Data: 15/03/2026
Descricao: Bloco para analise simples de series temporais.
"""

from __future__ import annotations

from statblocks.core.base_block import BaseBlock


class TimeSeriesNode(BaseBlock):
    """No para analise basica de serie temporal (ts + summary)."""

    NODE_NAME = "Time Series"

    def __init__(self) -> None:
        super().__init__()
        self.add_input("data")
        self.add_output("result")
        self.add_combo_menu("column", "Value Column", items=[""], tab="Parameters")
        self.add_text_input("frequency", "Frequency", text="1", tab="Parameters")
        self.add_text_input("start", "Start (optional)", text="", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        """Gera o codigo R para serie temporal."""
        data_var = inputs.get("data")
        if not data_var:
            raise ValueError("Time Series sem entrada: data")
        column = self.exigir_texto("column", "Value Column")
        freq = self.get_texto("frequency") or "1"
        start = self.get_texto("start")
        out_var = outputs.get("result", "result")
        if start:
            return (
                f"ts_obj <- ts({data_var}$`{column}`, frequency={freq}, start={start})\n"
                f"{out_var} <- summary(ts_obj)\n"
                f"print({out_var})"
            )
        return (
            f"ts_obj <- ts({data_var}$`{column}`, frequency={freq})\n"
            f"{out_var} <- summary(ts_obj)\n"
            f"print({out_var})"
        )
