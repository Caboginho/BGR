"""
Autor: George Silva Alves
Data: 14/03/2026
Descricao: Bloco para carregar dados via SQL.
"""

from __future__ import annotations

# Importa o bloco base do StatBlocks.
from statblocks.core.base_block import BaseBlock


class LoadSQLNode(BaseBlock):
    """No de importacao via SQL usando DBI."""

    NODE_NAME = "Load SQL"
    IS_TABLE_INPUT = True

    def __init__(self) -> None:
        super().__init__()
        # Saida principal com o data.frame carregado.
        self.add_output("data")
        # Expressao do driver (ex: RSQLite::SQLite()).
        self.add_text_input("driver", "Driver", text="RSQLite::SQLite()", tab="Parameters")
        # Expressao de conexao (ex: dbname=\"caminho.db\").
        self.add_text_input("connection", "Connection", text="dbname=\"data.db\"", tab="Parameters")
        # Query SQL.
        self.add_text_input("query", "Query", tab="Parameters")

    def generate_r(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        """Gera o codigo R para executar SQL."""
        driver = self.exigir_texto("driver", "Driver")
        connection = self.exigir_texto("connection", "Connection")
        query = self.exigir_texto("query", "Query")
        data_var = outputs.get("data", "data")

        return (
            "con <- DBI::dbConnect(" + driver + ", " + connection + ")\n"
            + f"{data_var} <- DBI::dbGetQuery(con, {query})\n"
            + "DBI::dbDisconnect(con)"
        )
