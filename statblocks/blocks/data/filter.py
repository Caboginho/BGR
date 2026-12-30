"""
Autor: George Silva Alves
Data: 14/03/2026
Descricao: Bloco para filtrar linhas de um data.frame.
"""

from __future__ import annotations

# Importa a classe base dos blocos.
from statblocks.core.base_block import BaseBlock


class FilterNode(BaseBlock):
    """No de filtro para data.frame usando uma condicao R."""

    NODE_NAME = "Filter"

    def __init__(self) -> None:
        super().__init__()
        # Entrada com o data.frame original.
        self.add_input("data")
        # Saida com o data.frame filtrado.
        self.add_output("data")
        # Campo de texto com a condicao R.
        self.add_text_input("condition", "Condition", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        """Gera o codigo R para aplicar o filtro."""
        # Recupera a variavel de entrada.
        data_var = inputs.get("data")
        if not data_var:
            raise ValueError("Filter sem entrada: data")
        # Recupera a condicao informada pelo usuario.
        condition = self.exigir_texto("condition", "Condition")
        # Define a variavel de saida.
        out_var = outputs.get("data", "data")
        # Usa subset() para filtrar.
        return f"{out_var} <- subset({data_var}, {condition})"
