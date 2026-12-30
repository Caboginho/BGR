"""
Autor: George Silva Alves
Data: 14/03/2026
Descricao: Bloco para carregar arquivo JSON.
"""

from __future__ import annotations

# Importa o bloco base do StatBlocks.
from statblocks.core.base_block import BaseBlock


class LoadJSONNode(BaseBlock):
    """No de importacao de JSON."""

    NODE_NAME = "Load JSON"
    IS_TABLE_INPUT = True

    def __init__(self) -> None:
        super().__init__()
        # Saida principal com o data.frame carregado.
        self.add_output("data")
        # Caminho do arquivo.
        self.add_text_input("file_path", "JSON File", tab="Parameters")
        # Opcao de flatten.
        self.add_text_input("flatten", "Flatten", text="TRUE", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        """Gera o codigo R para ler JSON."""
        file_path = self.exigir_texto("file_path", "JSON File")
        file_path = self.normalizar_caminho_r(file_path)
        flatten = self.get_texto("flatten") or "TRUE"
        data_var = outputs.get("data", "data")
        return f'{data_var} <- jsonlite::fromJSON("{file_path}", flatten={flatten})'
