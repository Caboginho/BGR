"""
Autor: George Silva Alves
Data: 14/03/2026
Descricao: Bloco para carregar arquivo TSV.
"""

from __future__ import annotations

# Importa o bloco base do StatBlocks.
from statblocks.core.base_block import BaseBlock


class LoadTSVNode(BaseBlock):
    """No de importacao de TSV."""

    NODE_NAME = "Load TSV"
    IS_TABLE_INPUT = True

    def __init__(self) -> None:
        super().__init__()
        # Saida principal com o data.frame carregado.
        self.add_output("data")
        # Caminho do arquivo.
        self.add_text_input("file_path", "TSV File", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        """Gera o codigo R para ler TSV."""
        file_path = self.exigir_texto("file_path", "TSV File")
        file_path = self.normalizar_caminho_r(file_path)
        data_var = outputs.get("data", "data")
        return f'{data_var} <- read.delim("{file_path}")'
