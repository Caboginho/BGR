"""
Autor: George Silva Alves
Data: 14/03/2026
Descricao: Bloco para carregar arquivo XLSX.
"""

from __future__ import annotations

# Importa o bloco base do StatBlocks.
from statblocks.core.base_block import BaseBlock


class LoadXLSXNode(BaseBlock):
    """No de importacao de XLSX."""

    NODE_NAME = "Load XLSX"
    IS_TABLE_INPUT = True

    def __init__(self) -> None:
        super().__init__()
        # Saida principal com o data.frame carregado.
        self.add_output("data")
        # Caminho do arquivo.
        self.add_text_input("file_path", "XLSX File", tab="Parameters")
        # Nome ou indice da planilha.
        self.add_text_input("sheet", "Sheet", text="1", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        """Gera o codigo R para ler XLSX."""
        file_path = self.exigir_texto("file_path", "XLSX File")
        file_path = self.normalizar_caminho_r(file_path)
        sheet = self.get_texto("sheet") or "1"
        data_var = outputs.get("data", "data")
        return (
            f'{data_var} <- as.data.frame('
            f'readxl::read_excel("{file_path}", sheet={sheet})'
            f')'
        )
