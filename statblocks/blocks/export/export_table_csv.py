"""
Autor: George Silva Alves
Data: 14/03/2026
Descricao: Bloco para exportar tabela em CSV.
"""

from __future__ import annotations

# Importa o bloco base do StatBlocks.
from statblocks.core.base_block import BaseBlock


class ExportTableCSVNode(BaseBlock):
    """No de exportacao de tabela para CSV."""

    NODE_NAME = "Export Table CSV"

    def __init__(self) -> None:
        super().__init__()
        # Entrada com o data.frame.
        self.add_input("data")
        # Saida simbolica para manter consistencia.
        self.add_output("result")
        # Caminho do arquivo.
        self.add_text_input("file_path", "CSV Path", text="\"dados_usuario/exportacoes/tabela.csv\"", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        """Gera o codigo R para exportar CSV."""
        data_var = inputs.get("data")
        if not data_var:
            raise ValueError("Export Table CSV sem entrada: data")
        path = self._normalizar_literal_r(self.exigir_texto("file_path", "CSV Path"))
        return f"write.csv({data_var}, file={path}, row.names=FALSE)"

    def _normalizar_literal_r(self, valor: str) -> str:
        """Garante que o caminho seja enviado como string valida para o R."""
        texto = (valor or "").strip()
        if not texto:
            texto = "dados_usuario/exportacoes/tabela.csv"
        if (texto.startswith('"') and texto.endswith('"')) or (
            texto.startswith("'") and texto.endswith("'")
        ):
            texto = texto[1:-1]
        texto = texto.replace("\\", "/").replace('"', '\\"')
        return f"\"{texto}\""
