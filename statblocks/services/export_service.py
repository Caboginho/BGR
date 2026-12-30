"""
Autor: George Silva Alves
Data: 21/03/2026
Descricao: Servico de exportacao de scripts, artefatos e pacote reproduzivel do BGR.
"""

from __future__ import annotations

import json
import shutil
import tempfile
import zipfile

from datetime import datetime
from pathlib import Path

from PySide6.QtWidgets import QFileDialog, QMessageBox


class ExportService:
    """Centraliza as exportacoes do BGR."""

    def __init__(self, window) -> None:
        self._window = window

    def exportar_r_reprodutivel(self) -> None:
        """Exporta um script R reprodutivel e comentado."""
        w = self._window
        script, erros = w._pipeline.gerar_script_reprodutivel()
        script = w._r_runtime_service.injetar_libraries_automaticas(
            script,
            w._pipeline_topology_service.coletar_nos_conectados(),
        )
        script = w._formatar_script_r(script)
        w.script_view.setPlainText(script)
        if erros:
            w._results_controller.mostrar_erros_pipeline(erros)
            return
        path, _ = QFileDialog.getSaveFileName(
            w,
            w._tr("export_r_script_title"),
            str(w._caminho_exportacao_padrao("pipeline.R")),
            "R Script (*.R)",
        )
        if not path:
            return
        w._pipeline.salvar_script(Path(path), script)

    def coletar_arquivos_entrada_pipeline(self, nodes: list[object]) -> list[Path]:
        """Coleta arquivos de entrada locais referenciados pelos blocos Load*."""
        w = self._window
        arquivos: list[Path] = []
        vistos: set[str] = set()
        for node in nodes:
            if not getattr(node, "IS_TABLE_INPUT", False):
                continue
            if not hasattr(node, "get_texto"):
                continue
            caminho = node.get_texto("file_path")
            if not caminho:
                continue
            path = w._preview_service.resolver_caminho_entrada(caminho)
            if path is None:
                continue
            try:
                real = path.resolve()
            except Exception:
                real = path
            if not real.exists() or not real.is_file():
                continue
            key = str(real)
            if key in vistos:
                continue
            vistos.add(key)
            arquivos.append(real)
        return arquivos

    def montar_rmarkdown_reprodutivel(self, script_r: str) -> str:
        """Monta um RMarkdown simples para reproducao cientifica."""
        data_geracao = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        header = (
            "---\n"
            "title: \"Relatorio Reprodutivel - BGR\"\n"
            "author: \"George Silva Alves\"\n"
            f"date: \"{data_geracao}\"\n"
            "output: html_document\n"
            "---\n\n"
            "# Objetivo\n\n"
            "Relatorio gerado automaticamente a partir do pipeline visual do BGR.\n\n"
            "# Codigo R do Pipeline\n\n"
            "```r\n"
        )
        footer = "\n```\n"
        return header + script_r.rstrip() + footer

    def exportar_rmarkdown_reprodutivel(self) -> None:
        """Exporta um arquivo .Rmd com o pipeline reprodutivel."""
        w = self._window
        script, erros = w._pipeline.gerar_script_reprodutivel()
        script = w._r_runtime_service.injetar_libraries_automaticas(
            script,
            w._pipeline_topology_service.coletar_nos_conectados(),
        )
        script = w._formatar_script_r(script)
        if erros:
            w._results_controller.mostrar_erros_pipeline(erros)
            return
        rmd_text = self.montar_rmarkdown_reprodutivel(script)
        destino, _ = QFileDialog.getSaveFileName(
            w,
            w._tr("export_rmarkdown_title"),
            str(w._caminho_exportacao_padrao("pipeline_report.Rmd")),
            "R Markdown (*.Rmd)",
        )
        if not destino:
            return
        Path(destino).write_text(rmd_text, encoding="utf-8")
        w.statusBar().showMessage(w._tr("rmarkdown_exported", path=destino))

    def exportar_pacote_reprodutivel(self) -> None:
        """Exporta zip com script, dados, sessao e metadados do pipeline."""
        w = self._window
        nodes = w._pipeline_topology_service.coletar_nos_conectados()
        if not nodes:
            QMessageBox.warning(w, w._tr("export_package_title"), w._tr("export_package_no_pipeline"))
            return
        script, erros = w._pipeline.gerar_script_reprodutivel(nodes)
        script = w._r_runtime_service.injetar_libraries_automaticas(script, nodes)
        script = w._formatar_script_r(script)
        if erros:
            w._results_controller.mostrar_erros_pipeline(erros)
            return
        destino, _ = QFileDialog.getSaveFileName(
            w,
            w._tr("export_package_title"),
            str(w._caminho_exportacao_padrao("bgr_reprodutivel.zip")),
            "ZIP (*.zip)",
        )
        if not destino:
            return
        with tempfile.TemporaryDirectory(prefix="statblocks_pkg_") as tmp:
            base = Path(tmp)
            (base / "data").mkdir(parents=True, exist_ok=True)
            (base / "pipeline").mkdir(parents=True, exist_ok=True)
            (base / "pipeline" / "pipeline.R").write_text(script, encoding="utf-8")
            (base / "pipeline" / "pipeline_report.Rmd").write_text(self.montar_rmarkdown_reprodutivel(script), encoding="utf-8")
            try:
                w.graph.save_session(str(base / "pipeline" / "pipeline.statblocks"))
            except Exception:
                pass
            arquivos = self.coletar_arquivos_entrada_pipeline(nodes)
            data_files: list[str] = []
            for arq in arquivos:
                nome = arq.name
                destino_data = base / "data" / nome
                try:
                    shutil.copyfile(str(arq), str(destino_data))
                    data_files.append(f"data/{nome}")
                except Exception:
                    continue
            metadata = {
                "generated_at": datetime.now().isoformat(),
                "author": "George Silva Alves",
                "backend_r": w._r_runtime_service.backend_execucao_r(),
                "didactic_mode": w._didactic_mode,
                "packages_detected": w._r_runtime_service.extrair_pacotes_do_script_r(script),
                "input_files": data_files,
                "notes": "Pacote gerado automaticamente pelo BGR.",
            }
            (base / "pipeline" / "metadata.json").write_text(json.dumps(metadata, indent=2, ensure_ascii=False), encoding="utf-8")
            with zipfile.ZipFile(destino, "w", compression=zipfile.ZIP_DEFLATED) as zf:
                for file in base.rglob("*"):
                    if file.is_file():
                        zf.write(file, arcname=str(file.relative_to(base)))
        w.statusBar().showMessage(w._tr("repro_package_exported", path=destino))

    def exportar_png_preview(self) -> None:
        """Exporta o PNG atual do painel de graficos."""
        w = self._window
        origem = None
        selecionados = w.graph.selected_nodes()
        if selecionados:
            node = selecionados[0]
            origem = w._plot_output_map.get(getattr(node, "id", ""))
        if origem is None:
            origem = Path("output") / "output.png"
        if not origem or not Path(origem).exists():
            QMessageBox.information(w, w._tr("export_png"), w._tr("export_png_no_plot"))
            return
        destino, _ = QFileDialog.getSaveFileName(
            w,
            w._tr("export_plot_png_title"),
            str(w._caminho_exportacao_padrao("grafico.png")),
            "PNG (*.png)",
        )
        if not destino:
            return
        shutil.copyfile(str(origem), destino)

    def exportar_pdf_output(self) -> None:
        """Exporta o PDF gerado na ultima execucao."""
        w = self._window
        origem = Path("output") / "output.pdf"
        if not origem.exists():
            QMessageBox.information(w, w._tr("export_pdf"), w._tr("export_pdf_no_output"))
            return
        destino, _ = QFileDialog.getSaveFileName(
            w,
            w._tr("export_plot_pdf_title"),
            str(w._caminho_exportacao_padrao("grafico.pdf")),
            "PDF (*.pdf)",
        )
        if not destino:
            return
        shutil.copyfile(str(origem), destino)

    def exportar_csv_preview(self) -> None:
        """Exporta a tabela atual exibida no painel de tabelas."""
        w = self._window
        origem = None
        selecionados = w.graph.selected_nodes()
        if selecionados:
            node = selecionados[0]
            origem = w._table_output_map.get(getattr(node, "id", ""))
        if origem is None:
            origem = Path("output") / "preview_table.csv"
        if not origem or not Path(origem).exists():
            QMessageBox.information(w, w._tr("export_csv"), w._tr("export_csv_no_table"))
            return
        destino, _ = QFileDialog.getSaveFileName(
            w,
            w._tr("export_table_csv_title"),
            str(w._caminho_exportacao_padrao("tabela.csv")),
            "CSV (*.csv)",
        )
        if not destino:
            return
        shutil.copyfile(str(origem), destino)

    def exportar_imagem_pipeline(self) -> None:
        """Exporta uma imagem do estado atual do canvas."""
        w = self._window
        destino, _ = QFileDialog.getSaveFileName(
            w,
            w._tr("export_pipeline_image_title"),
            str(w._caminho_exportacao_padrao("pipeline.png")),
            "PNG (*.png)",
        )
        if not destino:
            return
        pixmap = w.graph.widget.grab()
        if pixmap.isNull():
            QMessageBox.warning(w, w._tr("export_pipeline_image_title"), w._tr("export_pipeline_image_fail"))
            return
        pixmap.save(destino, "PNG")
