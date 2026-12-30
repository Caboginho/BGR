"""
Autor: George Silva Alves
Data: 14/03/2026
Descricao: Bloco para exportar tabela em TXT.
"""

from __future__ import annotations

# Importa o bloco base do StatBlocks.
from statblocks.core.base_block import BaseBlock


class ExportTableTXTNode(BaseBlock):
    """No de exportacao de tabela para TXT."""

    NODE_NAME = "Export Table TXT"

    def __init__(self) -> None:
        super().__init__()
        # Entrada com o data.frame.
        self.add_input("data")
        # Saida simbolica para manter consistencia.
        self.add_output("result")
        # Caminho do arquivo.
        self.add_text_input("file_path", "TXT Path", text="\"dados_usuario/exportacoes/tabela.txt\"", tab="Parameters")
        # Separador do TXT.
        self.add_text_input("sep", "Separator", text="\"\\t\"", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        """Gera o codigo R para exportar TXT."""
        data_var = inputs.get("data")
        if not data_var:
            raise ValueError("Export Table TXT sem entrada: data")
        path = self._normalizar_caminho_r(self.exigir_texto("file_path", "TXT Path"))
        sep = self._normalizar_texto_r(self.get_texto("sep") or "\\t")
        return f"write.table({data_var}, file={path}, sep={sep}, row.names=FALSE)"

    def _normalizar_caminho_r(self, valor: str) -> str:
        """Garante caminho de arquivo valido para o R."""
        texto = (valor or "").strip()
        if not texto:
            texto = "dados_usuario/exportacoes/tabela.txt"
        if (texto.startswith('"') and texto.endswith('"')) or (
            texto.startswith("'") and texto.endswith("'")
        ):
            texto = texto[1:-1]
        texto = texto.replace("\\", "/").replace('"', '\\"')
        return f"\"{texto}\""

    def _normalizar_texto_r(self, valor: str) -> str:
        """Normaliza textos simples (ex.: separador) preservando barras invertidas."""
        texto = (valor or "").strip()
        if not texto:
            texto = "\\t"
        if (texto.startswith('"') and texto.endswith('"')) or (
            texto.startswith("'") and texto.endswith("'")
        ):
            texto = texto[1:-1]
        texto = texto.replace('"', '\\"')
        return f"\"{texto}\""
