"""
Autor: George Silva Alves
Data: 14/03/2026
Descricao: Bloco para carregar arquivo TXT com delimitador configuravel.
"""

from __future__ import annotations

# Importa o bloco base do StatBlocks.
from statblocks.core.base_block import BaseBlock


class LoadTXTNode(BaseBlock):
    """No de importacao de TXT."""

    NODE_NAME = "Load TXT"
    IS_TABLE_INPUT = True

    def __init__(self) -> None:
        super().__init__()
        # Saida principal com o data.frame carregado.
        self.add_output("data")
        # Caminho do arquivo.
        self.add_text_input("file_path", "TXT File", tab="Parameters")
        # Separador (padrao TAB).
        self.add_text_input("sep", "Separator", text="\"\\t\"", tab="Parameters")
        # Indica se ha cabecalho.
        self.add_text_input("header", "Header", text="TRUE", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        """Gera o codigo R para ler TXT."""
        file_path = self.exigir_texto("file_path", "TXT File")
        file_path = self.normalizar_caminho_r(file_path)
        sep = self.get_texto("sep") or "\"\\t\""
        header = self.get_texto("header") or "TRUE"
        data_var = outputs.get("data", "data")
        return f'{data_var} <- read.table("{file_path}", sep={sep}, header={header})'
