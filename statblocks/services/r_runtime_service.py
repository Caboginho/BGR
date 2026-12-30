"""
Autor: George Silva Alves
Data: 22/03/2026
Descricao: Centraliza backend de execucao R, dependencias, processo e logs do BGR.
"""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

try:
    import psutil  # type: ignore
except Exception:
    psutil = None

from PySide6.QtCore import QProcess, QProcessEnvironment
from PySide6.QtWidgets import QMessageBox

from statblocks.blocks.auto_generator.r_block_generator import RBlockGenerator
from statblocks.execution.r_runner import (
    construir_ambiente_r,
    detectar_backend_r,
    obter_executavel_rscript,
    rpy2_disponivel,
)
from statblocks.services.bootstrap_service import (
    ocultar_console_qprocess,
    subprocess_sem_console_kwargs,
)


class RRuntimeService:
    """Concentra a integracao de runtime com o ecossistema R."""

    def __init__(self, window) -> None:
        self._window = window

    def backend_execucao_r(self) -> str:
        """Resolve o backend efetivo de execucao."""
        w = self._window
        if w._r_backend == "auto":
            return detectar_backend_r("auto")
        if w._r_backend == "rpy2" and not rpy2_disponivel():
            return "rscript"
        return w._r_backend

    def atualizar_menu_backend_r(self) -> None:
        """Atualiza os checks do menu e labels de backend."""
        w = self._window
        if hasattr(w, "_acao_backend_auto"):
            w._acao_backend_auto.setChecked(w._r_backend == "auto")
        if hasattr(w, "_acao_backend_rscript"):
            w._acao_backend_rscript.setChecked(w._r_backend == "rscript")
        if hasattr(w, "_acao_backend_rpy2"):
            w._acao_backend_rpy2.setChecked(w._r_backend == "rpy2")
        backend_real = self.backend_execucao_r()
        if hasattr(w, "_backend_label"):
            w._backend_label.setText(f"Backend R: {backend_real}")

    def definir_backend_r(self, backend: str) -> None:
        """Permite alternar backend entre auto, rscript e rpy2."""
        w = self._window
        backend = (backend or "auto").strip().lower()
        if backend not in {"auto", "rscript", "rpy2"}:
            backend = "auto"
        if backend == "rpy2" and not rpy2_disponivel():
            QMessageBox.warning(w, w._tr("backend_title"), w._tr("backend_rpy2_unavailable"))
            self.atualizar_menu_backend_r()
            return
        w._r_backend = backend
        self.atualizar_menu_backend_r()
        w.statusBar().showMessage(w._tr("backend_defined", backend=self.backend_execucao_r()))

    def pacotes_base_r(self) -> set[str]:
        """Retorna pacotes base/recomendados que nao precisam de instalacao manual."""
        return {
            "base",
            "compiler",
            "datasets",
            "graphics",
            "grdevices",
            "grid",
            "methods",
            "parallel",
            "splines",
            "stats",
            "stats4",
            "tcltk",
            "tools",
            "utils",
        }

    def extrair_pacotes_do_script_r(self, script_text: str) -> list[str]:
        """Extrai pacotes usados no script R via library/require e operador ::."""
        if not script_text:
            return []
        pacotes: set[str] = set()
        padrao_unquoted = re.compile(r"\b(?:library|require)\(\s*(?:package\s*=\s*)?([A-Za-z][A-Za-z0-9._]*)\s*(?:,|\))")
        padrao_quoted = re.compile(r"\b(?:library|require)\(\s*(?:package\s*=\s*)?[\"']([A-Za-z][A-Za-z0-9._]*)[\"']")
        padrao_namespace = re.compile(r"\b([A-Za-z][A-Za-z0-9._]*)::")
        ignorar = {"pkg", "package"}
        for match in padrao_unquoted.findall(script_text):
            nome = (match or "").strip()
            if nome and nome not in ignorar:
                pacotes.add(nome)
        for match in padrao_quoted.findall(script_text):
            nome = (match or "").strip()
            if nome:
                pacotes.add(nome)
        for match in padrao_namespace.findall(script_text):
            nome = (match or "").strip()
            if nome:
                pacotes.add(nome)
        base = self.pacotes_base_r()
        return sorted(p for p in pacotes if p.lower() not in base)

    def pacotes_automaticos_nos(self, nodes: list[object]) -> list[str]:
        """Coleta pacotes de blocos auto-gerados presentes no pipeline."""
        w = self._window
        pacotes: set[str] = set()
        for node in nodes:
            node_type = w._node_registry_service.tipo_no(node)
            if not node_type:
                continue
            info = w._auto_node_info.get(node_type, {})
            pacote = (info.get("package") or "").strip()
            if pacote and re.match(r"^[A-Za-z][A-Za-z0-9._]*$", pacote):
                pacotes.add(pacote)
        return sorted(pacotes)

    def injetar_libraries_automaticas(self, script_text: str, nodes: list[object]) -> str:
        """Prefixa library() para pacotes de blocos auto quando nao estao no script."""
        if not script_text:
            return script_text
        pacotes_auto = self.pacotes_automaticos_nos(nodes)
        if not pacotes_auto:
            return script_text
        padrao_unquoted = re.compile(r"\b(?:library|require)\(\s*(?:package\s*=\s*)?([A-Za-z][A-Za-z0-9._]*)\s*(?:,|\))")
        padrao_quoted = re.compile(r"\b(?:library|require)\(\s*(?:package\s*=\s*)?[\"']([A-Za-z][A-Za-z0-9._]*)[\"']")
        ja_presentes: set[str] = set()
        for match in padrao_unquoted.findall(script_text):
            nome = (match or "").strip()
            if nome:
                ja_presentes.add(nome)
        for match in padrao_quoted.findall(script_text):
            nome = (match or "").strip()
            if nome:
                ja_presentes.add(nome)
        faltantes = [p for p in pacotes_auto if p not in ja_presentes]
        if not faltantes:
            return script_text
        prefixo = "\n".join(
            f"suppressWarnings(suppressPackageStartupMessages(library({pkg})))"
            for pkg in sorted(faltantes)
        )
        return f"{prefixo}\n\n{script_text}"

    def atualizar_lista_pacotes_instalados(self, force_refresh: bool = False) -> set[str]:
        """Atualiza cache local de pacotes instalados no R."""
        w = self._window
        if w._installed_packages_set and not force_refresh:
            return set(w._installed_packages_set)
        backend_exec = self.backend_execucao_r()
        try:
            if backend_exec == "rpy2":
                from rpy2 import robjects  # type: ignore
                valores = list(robjects.r('rownames(installed.packages())'))
                pacotes = [str(v) for v in valores]
            else:
                pacotes = RBlockGenerator().listar_pacotes_instalados()
        except Exception:
            pacotes = w._installed_packages
        w._installed_packages = sorted(set(pacotes))
        w._installed_packages_set = set(w._installed_packages)
        return set(w._installed_packages_set)

    def instalar_pacotes_ausentes(self, pacotes: list[str]) -> tuple[bool, str]:
        """Instala pacotes R ausentes automaticamente."""
        validos = sorted({p for p in pacotes if p and re.match(r"^[A-Za-z][A-Za-z0-9._]*$", p)})
        if not validos:
            return True, ""
        vetor = ", ".join(f"\"{p}\"" for p in validos)
        script = (
            "options(repos = c(CRAN = 'https://cloud.r-project.org'))\n"
            "options(timeout = 600)\n"
            "if (.Platform$OS.type == 'windows') options(download.file.method = 'wininet')\n"
            "dest_lib <- Sys.getenv('R_LIBS_USER')\n"
            "if (nzchar(dest_lib) && !dir.exists(dest_lib)) dir.create(dest_lib, recursive=TRUE, showWarnings=FALSE)\n"
            "if (nzchar(dest_lib)) .libPaths(unique(c(dest_lib, .libPaths())))\n"
            f"pkgs <- c({vetor})\n"
            "inst <- rownames(installed.packages())\n"
            "faltantes <- setdiff(pkgs, inst)\n"
            "if (length(faltantes) > 0) {\n"
            "  if (nzchar(dest_lib)) {\n"
            "    install.packages(faltantes, dependencies=c('Depends','Imports','LinkingTo'), type='binary', lib=dest_lib)\n"
            "  } else {\n"
            "    install.packages(faltantes, dependencies=c('Depends','Imports','LinkingTo'), type='binary')\n"
            "  }\n"
            "}\n"
            "inst2 <- rownames(installed.packages())\n"
            "ainda <- setdiff(pkgs, inst2)\n"
            "if (length(ainda) > 0) {\n"
            "  stop(paste(ainda, collapse=','))\n"
            "}\n"
        )
        backend_exec = self.backend_execucao_r()
        if backend_exec == "rpy2":
            ok, detalhe = self.executar_expressao_rpy2(script)
            if not ok:
                return False, detalhe or "Nao foi possivel instalar dependencias do R via rpy2."
        else:
            try:
                result = subprocess.run(
                    [obter_executavel_rscript("rscript"), "-e", script],
                    capture_output=True,
                    text=True,
                    timeout=1800,
                    env=construir_ambiente_r(),
                    **subprocess_sem_console_kwargs(),
                )
            except Exception as exc:
                return False, f"Falha ao instalar pacotes R: {exc}"
            if result.returncode != 0:
                detalhe = (result.stderr or result.stdout or "").strip()
                if not detalhe:
                    detalhe = "Nao foi possivel instalar dependencias do R."
                return False, detalhe
        self.atualizar_lista_pacotes_instalados(force_refresh=True)
        return True, f"Pacotes instalados automaticamente: {', '.join(validos)}"

    def executar_expressao_rpy2(self, script: str) -> tuple[bool, str]:
        """Executa uma expressao R simples usando rpy2."""
        try:
            from rpy2 import robjects  # type: ignore
            robjects.r(script)
            return True, ""
        except Exception as exc:
            return False, str(exc)

    def garantir_dependencias_r(self, script_text: str) -> tuple[bool, str]:
        """Detecta dependencias do script e instala pacotes faltantes."""
        pacotes = self.extrair_pacotes_do_script_r(script_text)
        if not pacotes:
            return True, ""
        instalados = self.atualizar_lista_pacotes_instalados()
        faltantes = [p for p in pacotes if p not in instalados]
        if not faltantes:
            return True, ""
        return self.instalar_pacotes_ausentes(faltantes)

    def start_r_process(self, script_path: Path, on_finish, clear_log: bool = True, script_text: str | None = None) -> None:
        """Inicia o Rscript em modo nao bloqueante."""
        w = self._window
        if w._r_process is not None:
            w._r_process.deleteLater()

        w._r_output_buffer = []
        w._r_error_buffer = []
        if hasattr(w, "_log_view"):
            if clear_log:
                w._log_view.clear()
            w._log_view.appendPlainText(f"> {w._tr('executing_label')} ({self.backend_execucao_r()}): {script_path}")
            if script_text:
                w._log_view.appendPlainText(w._tr("script_header_start"))
                w._log_view.appendPlainText(script_text)
                w._log_view.appendPlainText(w._tr("script_header_end"))

        if not script_text and script_path.exists():
            try:
                script_text = script_path.read_text(encoding="utf-8")
            except Exception:
                script_text = ""

        ok_dependencias, msg_dependencias = self.garantir_dependencias_r(script_text or "")
        if msg_dependencias and hasattr(w, "_log_view"):
            w._log_view.appendPlainText(msg_dependencias)
        if not ok_dependencias:
            QMessageBox.critical(
                w,
                w._tr("r_dependencies"),
                w._tr("r_dependencies_prepare_fail", details=msg_dependencias),
            )
            w._r_running = False
            w._apply_pipeline_visual_state("stopped")
            w._set_active(False)
            w.statusBar().showMessage(w._tr("r_dependency_cancelled"))
            return

        backend_exec = self.backend_execucao_r()
        w._r_process = QProcess(w)
        if backend_exec == "rpy2":
            w._r_process.setProgram(sys.executable)
            w._r_process.setArguments(["-m", "statblocks.execution.r_runner", "--backend", "rpy2", "--script", str(script_path)])
        else:
            w._r_process.setProgram(obter_executavel_rscript("rscript"))
            w._r_process.setArguments([str(script_path)])
            env_qt = QProcessEnvironment.systemEnvironment()
            for chave, valor in construir_ambiente_r().items():
                env_qt.insert(chave, valor)
            w._r_process.setProcessEnvironment(env_qt)
        diretorio_trabalho = w._diretorio_base_execucao()
        if diretorio_trabalho.exists():
            w._r_process.setWorkingDirectory(str(diretorio_trabalho))
        w._r_process.readyReadStandardOutput.connect(self.on_r_stdout)
        w._r_process.readyReadStandardError.connect(self.on_r_stderr)
        ocultar_console_qprocess(w._r_process)
        w._r_running = True

        def _finished(exit_code, _status):
            w._r_running = False
            logs_texto = "\n".join(w._r_output_buffer)
            if exit_code != 0:
                erro = "\n".join(w._r_error_buffer or w._r_output_buffer) or "Rscript falhou."
                QMessageBox.critical(w, w._tr("r_execution_failed"), erro)
                w.statusBar().showMessage(w._tr("r_execution_error_status"))
                w._results_controller.mostrar_erro_assistido(erro)
                w._apply_pipeline_visual_state("stopped")
                w._set_active(False)
            else:
                w.statusBar().showMessage(w._tr("execution_finished"))
                on_finish()
                w._results_controller.mostrar_explicacao_estatistica(logs_texto)
            if w._pending_render_node is not None and not w._r_running:
                node = w._pending_render_node
                kind = w._pending_render_kind
                w._pending_render_node = None
                w._pending_render_kind = None
                if kind == "plot":
                    w._preview_service.render_plot_for_node(node)
                elif kind == "table":
                    w._preview_service.render_table_for_node(node)
                elif kind == "stats":
                    w._preview_service.render_stats_for_node(node)

        w._r_process.finished.connect(_finished)
        w._r_process.start()

    def on_r_stdout(self) -> None:
        """Captura stdout do Rscript."""
        w = self._window
        if not w._r_process:
            return
        data = w._r_process.readAllStandardOutput().data().decode("utf-8", errors="ignore")
        if data:
            w._r_output_buffer.append(data.strip())
            if hasattr(w, "_log_view"):
                for linha in data.splitlines():
                    w._log_view.appendPlainText(linha)

    def on_r_stderr(self) -> None:
        """Captura stderr do Rscript."""
        w = self._window
        if not w._r_process:
            return
        data = w._r_process.readAllStandardError().data().decode("utf-8", errors="ignore")
        if data:
            w._r_output_buffer.append(data.strip())
            if hasattr(w, "_log_view"):
                for linha in data.splitlines():
                    linha_txt = linha.strip()
                    if not linha_txt:
                        continue
                    if self.stderr_r_eh_informativo(linha_txt):
                        w._log_view.appendPlainText(f"{w._tr('r_info_prefix')} {linha_txt}")
                        continue
                    w._r_error_buffer.append(linha_txt)
                    w._log_view.appendPlainText(f"{w._tr('r_error_prefix')} {linha_txt}")

    def stderr_r_eh_informativo(self, linha: str) -> bool:
        """Filtra mensagens conhecidas do R que nao representam falha real."""
        texto = (linha or "").strip()
        if not texto:
            return True
        informativos = (
            "Attaching package:",
            "The following objects are masked from",
            "filter, lag",
            "intersect, setdiff, setequal, union",
            "Registered S3 method overwritten by",
            "Warning message:",
            "was built under R version",
        )
        return any(chave in texto for chave in informativos)

    def pause_pipeline(self) -> None:
        """Pausa a execucao do Rscript."""
        w = self._window
        if not w._r_process or not w._r_running:
            return
        if psutil is None:
            QMessageBox.information(w, w._tr("pause_title"), "Pause requer o pacote psutil instalado.")
            return
        try:
            pid = w._r_process.processId()
            if pid:
                p = psutil.Process(pid)
                if p.status() == psutil.STATUS_STOPPED:
                    p.resume()
                    w._paused = False
                    w._apply_pipeline_visual_state("running")
                    w.statusBar().showMessage(w._tr("execution_resumed"))
                else:
                    p.suspend()
                    w._paused = True
                    w._apply_pipeline_visual_state("paused")
                    w.statusBar().showMessage(w._tr("execution_paused"))
        except Exception as exc:
            QMessageBox.warning(w, w._tr("pause_title"), str(exc))

    def stop_pipeline(self) -> None:
        """Interrompe a execucao do Rscript."""
        w = self._window
        if not w._r_process or not w._r_running:
            return
        w._r_process.kill()
        w._r_running = False
        w._paused = False
        w.statusBar().showMessage(w._tr("execution_stopped"))
        w._apply_pipeline_visual_state("stopped")
        w._set_active(False)
