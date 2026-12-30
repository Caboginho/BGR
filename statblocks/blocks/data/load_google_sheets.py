"""
Autor: George Silva Alves
Data: 15/03/2026
Descricao: Bloco para carregar dados do Google Sheets.
"""

from __future__ import annotations

from statblocks.core.base_block import BaseBlock


class LoadGoogleSheetsNode(BaseBlock):
    """No de importacao via Google Sheets."""

    NODE_NAME = "Load Google Sheets"
    IS_TABLE_INPUT = True

    def __init__(self) -> None:
        super().__init__()
        self.add_output("data")
        # URL da planilha ou ID.
        self.add_text_input("sheet_url", "Sheet URL", tab="Parameters")
        # Nome/indice da aba.
        self.add_text_input("sheet_name", "Sheet Name (optional)", text="\"\"", tab="Parameters")
        self.add_combo_menu(
            "auth_mode",
            "Access",
            items=["Public (no sign-in)", "OAuth (private)"],
            tab="Parameters",
        )

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        """Gera o codigo R para ler Google Sheets."""
        url = self.exigir_texto("sheet_url", "Sheet URL")
        sheet_name = self.get_texto("sheet_name")
        auth_mode = (self.get_texto("auth_mode") or "Public (no sign-in)").strip().lower()
        data_var = outputs.get("data", "data")
        auth_code = (
            "googlesheets4::gs4_auth()\n"
            if auth_mode.startswith("oauth")
            else "googlesheets4::gs4_deauth()\n"
        )
        if sheet_name:
            return auth_code + f'{data_var} <- googlesheets4::read_sheet("{url}", sheet={sheet_name})'
        return auth_code + f'{data_var} <- googlesheets4::read_sheet("{url}")'
