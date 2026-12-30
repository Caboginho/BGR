"""
Autor: George Silva Alves
Data: 14/03/2026
Descricao: Bloco para regressao linear simples.
"""

from __future__ import annotations

from statblocks.core.base_block import BaseBlock


class LinearRegressionNode(BaseBlock):
    """No de regressao linear simples (lm)."""

    NODE_NAME = "Linear Regression"

    def __init__(self) -> None:
        super().__init__()
        self.add_input("data")
        self.add_output("model")
        # Usa combo para permitir escolha de colunas do dataset.
        self.add_combo_menu("x", "X Column", items=[""], tab="Parameters")
        self.add_combo_menu("y", "Y Column", items=[""], tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        """Gera o codigo R para regressao linear."""
        data_var = inputs.get("data")
        if not data_var:
            raise ValueError("Linear Regression sem entrada: data")
        x = self.exigir_texto("x", "X Column")
        y = self.exigir_texto("y", "Y Column")
        model_var = outputs.get("model", "model")
        return f"{model_var} <- lm({y} ~ {x}, data = {data_var})\nprint(summary({model_var}))"
