"""
Autor: George Silva Alves
Data: 14/03/2026
Descricao: Bloco para carregar arquivo CSV.
"""

from __future__ import annotations

from statblocks.core.base_block import BaseBlock


class LoadCSVNode(BaseBlock):
    """No de importacao de CSV."""

    NODE_NAME = "Load CSV"
    IS_TABLE_INPUT = True

    def __init__(self) -> None:
        super().__init__()
        # Saida principal com o data.frame carregado
        self.add_output("data")
        self.add_text_input("file_path", "CSV File", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        """Gera o codigo R para ler o CSV."""
        file_path = self.exigir_texto("file_path", "CSV File")
        file_path = self.normalizar_caminho_r(file_path)
        data_var = outputs.get("data", "data")
        return f'{data_var} <- read.csv("{file_path}")'
