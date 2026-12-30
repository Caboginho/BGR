"""
Autor: George Silva Alves
Data: 14/03/2026
Descricao: Bloco para exportar tabela em PDF.
"""

from __future__ import annotations

# Importa o bloco base do StatBlocks.
from statblocks.core.base_block import BaseBlock


class ExportTablePDFNode(BaseBlock):
    """No de exportacao de tabela para PDF."""

    NODE_NAME = "Export Table PDF"

    def __init__(self) -> None:
        super().__init__()
        # Entrada com o data.frame.
        self.add_input("data")
        # Saida simbolica para manter consistencia.
        self.add_output("result")
        # Caminho do arquivo.
        self.add_text_input("file_path", "PDF Path", text="\"dados_usuario/exportacoes/tabela.pdf\"", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        """Gera o codigo R para exportar PDF."""
        data_var = inputs.get("data")
        if not data_var:
            raise ValueError("Export Table PDF sem entrada: data")
        path = self._normalizar_literal_r(self.exigir_texto("file_path", "PDF Path"))
        # Evita dependencia externa (gridExtra) para garantir execucao em ambiente limpo.
        # A tabela e impressa em formato textual dentro do PDF.
        return (
            f"pdf({path})\n"
            f"print(utils::head({data_var}, 200))\n"
            "invisible(grDevices::dev.off())"
        )

    def _normalizar_literal_r(self, valor: str) -> str:
        """Garante que o caminho seja serializado como string valida no R."""
        texto = (valor or "").strip()
        if not texto:
            texto = "dados_usuario/exportacoes/tabela.pdf"
        if (texto.startswith('"') and texto.endswith('"')) or (
            texto.startswith("'") and texto.endswith("'")
        ):
            texto = texto[1:-1]
        texto = texto.replace("\\", "/").replace('"', '\\"')
        return f"\"{texto}\""
