"""
Autor: George Silva Alves
Data: 24/03/2026
Descricao: Testes de regressao para resolucao de caminhos e preview do BGR.
"""

from __future__ import annotations

import json
import io
import os
import sqlite3
import tempfile
import unittest

from pathlib import Path
from unittest.mock import patch

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from PySide6.QtWidgets import QApplication

from statblocks.blocks.data.load_api import LoadAPINode
from statblocks.blocks.data.load_google_sheets import LoadGoogleSheetsNode
from statblocks.blocks.data.load_sql import LoadSQLNode
from statblocks.services.preview_service import PreviewService


class _FakeWindow:
    def __init__(self, base_dir: Path) -> None:
        self._base_dir = base_dir
        self._dados_usuario_dir = base_dir / "dados_usuario"
        self._preview_df_cache = {}

    def _diretorio_base_execucao(self) -> Path:
        return self._base_dir

    def _diretorio_dados_usuario(self) -> Path:
        return self._dados_usuario_dir


class TestPreviewService(unittest.TestCase):
    """Cobre comportamentos basicos de preview sem depender da UI completa."""

    @classmethod
    def setUpClass(cls) -> None:
        cls._app = QApplication.instance() or QApplication([])

    def test_resolver_caminho_entrada_prioriza_dados_usuario_data(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            user_data = base / "dados_usuario" / "data"
            bundle_data = base / "data"
            user_data.mkdir(parents=True)
            bundle_data.mkdir(parents=True)
            (user_data / "exemplo.csv").write_text("a,b\n1,2\n", encoding="utf-8")
            (bundle_data / "exemplo.csv").write_text("a,b\n3,4\n", encoding="utf-8")

            service = PreviewService(_FakeWindow(base))
            resolved = service.resolver_caminho_entrada("exemplo.csv")

            self.assertEqual(resolved, user_data / "exemplo.csv")

    def test_normalizar_separador_e_sheet_preview(self) -> None:
        service = PreviewService(_FakeWindow(Path.cwd()))
        self.assertEqual(service.normalizar_separador_texto(r"\t"), "\t")
        self.assertEqual(service.normalizar_separador_texto(";"), ";")
        self.assertEqual(service.resolver_sheet_excel_preview("1"), 0)
        self.assertEqual(service.resolver_sheet_excel_preview("Planilha1"), "Planilha1")

    def test_preview_sql_sqlite_aceita_expressao_de_string_r(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            database = base / "dados.db"
            conn = sqlite3.connect(database)
            with conn:
                conn.execute("CREATE TABLE amostra (grupo TEXT, valor REAL)")
                conn.executemany(
                    "INSERT INTO amostra VALUES (?, ?)",
                    [("A", 1.5), ("B", 2.5)],
                )
            conn.close()

            node = LoadSQLNode()
            self.assertTrue(node.IS_TABLE_INPUT)
            node.set_property("connection", f'dbname="{database}"', push_undo=False)
            node.set_property("query", '"SELECT grupo, valor FROM amostra"', push_undo=False)
            dataframe = PreviewService(_FakeWindow(base)).ler_dataframe_preview(node)

            self.assertIsNotNone(dataframe)
            self.assertEqual(list(dataframe.columns), ["grupo", "valor"])
            self.assertEqual(len(dataframe), 2)

    def test_preview_api_json_local_em_caminho_relativo(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            data_dir = base / "dados_usuario" / "data"
            data_dir.mkdir(parents=True)
            (data_dir / "api.json").write_text(
                json.dumps([{"id": 1, "grupo": "A"}, {"id": 2, "grupo": "B"}]),
                encoding="utf-8",
            )

            node = LoadAPINode()
            node.set_property("url", "dados_usuario/data/api.json", push_undo=False)
            dataframe = PreviewService(_FakeWindow(base)).ler_dataframe_preview(node)

            self.assertIsNotNone(dataframe)
            self.assertEqual(list(dataframe.columns), ["id", "grupo"])
            self.assertEqual(len(dataframe), 2)

    def test_preview_google_sheets_publico_e_mapeado_para_csv(self) -> None:
        node = LoadGoogleSheetsNode()
        node.set_property(
            "sheet_url",
            "https://docs.google.com/spreadsheets/d/1BxiMVs0XRA5nFMdKvBdBZjgmUUqptlbs74OgvE2upms/edit#gid=0",
            push_undo=False,
        )
        node.set_property("sheet_name", '"Class Data"', push_undo=False)
        code_public = node.generate_r({}, {"data": "sheet_data"})
        self.assertIn("googlesheets4::gs4_deauth()", code_public)
        node.set_property("auth_mode", "OAuth (private)", push_undo=False)
        code_private = node.generate_r({}, {"data": "sheet_data"})
        self.assertIn("googlesheets4::gs4_auth()", code_private)
        response = io.BytesIO(b"name,score\nAna,10\nBia,12\n")
        with patch("statblocks.services.preview_service.urlopen", return_value=response) as open_url:
            dataframe = PreviewService(_FakeWindow(Path.cwd())).ler_dataframe_preview(node)

        open_url.assert_called_once_with(
            "https://docs.google.com/spreadsheets/d/1BxiMVs0XRA5nFMdKvBdBZjgmUUqptlbs74OgvE2upms/export?format=csv&gid=0",
            timeout=10,
        )
        self.assertIsNotNone(dataframe)
        self.assertEqual(list(dataframe.columns), ["name", "score"])
        self.assertEqual(len(dataframe), 2)


if __name__ == "__main__":
    unittest.main()
