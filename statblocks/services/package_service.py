"""
Autor: George Silva Alves
Data: 21/03/2026
Descricao: Gerencia pacotes R, blocos auto-gerados e help em background.
"""

from __future__ import annotations

import time

from PySide6.QtCore import QObject, QThread, Qt, Slot
from PySide6.QtWidgets import QInputDialog, QMessageBox
from NodeGraphQt.errors import NodeRegistrationError

from statblocks.blocks.auto_generator.r_block_generator import (
    RBlockGenerator,
    obter_diretorio_cache_auto_generator,
)
from statblocks.services.workers import (
    PackageSyncWorker,
    RHelpWorker,
    buscar_help_r_sync,
    carregar_help_cache_local,
    ler_funcoes_cache_auto,
)


class PackageService(QObject):
    """Centraliza a gestao de pacotes R e blocos dinamicos do BGR."""

    def __init__(self, window) -> None:
        super().__init__(window)
        self._window = window

    def _indexar_classes_auto(self, pacote: str, classes: list[type]) -> None:
        """Indexa classes auto-geradas por tipo sem registrar tudo de imediato."""
        w = self._window
        pacote_cache = dict(w._auto_class_cache.get(pacote, {}))
        for cls in classes:
            node_type = f"{getattr(cls, '__identifier__', 'statblocks')}.{cls.__name__}"
            pacote_cache[node_type] = cls
        w._auto_class_cache[pacote] = pacote_cache

    def _resolver_info_auto_por_tipo(self, node_type: str) -> dict[str, object]:
        """Resolve metadados de um auto-bloco a partir dos caches locais."""
        w = self._window
        info = dict(w._auto_node_info.get(node_type, {}) or {})
        if info:
            return info
        gerador = RBlockGenerator()
        cache_dir = obter_diretorio_cache_auto_generator()
        for cache_path in sorted(cache_dir.glob("*.json")):
            pacote = cache_path.stem
            funcoes = self.ler_funcoes_cache(pacote)
            if pacote and pacote not in w._auto_functions_map:
                w._auto_functions_map[pacote] = funcoes
                w._auto_loaded_packages.add(pacote)
            for func in funcoes:
                nome = str(func.get("name") or "").strip()
                if not nome:
                    continue
                tipo = f"statblocks.{gerador.class_name(pacote, nome)}"
                dados = {
                    "package": pacote,
                    "func": nome,
                    "category": func.get("category", ""),
                    "args": list(func.get("args", []) or []),
                    "title": func.get("title", ""),
                }
                w._auto_node_info.setdefault(tipo, dados)
                if tipo == node_type:
                    return dados
        return {}

    def garantir_no_auto_registrado(self, node_type: str) -> None:
        """Registra sob demanda um auto-bloco antes de criar ou carregar o no."""
        w = self._window
        if not node_type or node_type in w._auto_registered_types:
            return
        info = self._resolver_info_auto_por_tipo(node_type)
        pacote = str(info.get("package") or "").strip()
        if not pacote:
            return
        pacote_cache = dict(w._auto_class_cache.get(pacote, {}) or {})
        cls = pacote_cache.get(node_type)
        if cls is None:
            try:
                _, classes = RBlockGenerator().carregar_blocos_do_cache(pacote)
            except RuntimeError:
                _, classes = RBlockGenerator().gerar_blocos(pacote)
            self._indexar_classes_auto(pacote, classes)
            cls = w._auto_class_cache.get(pacote, {}).get(node_type)
        if cls is None:
            raise RuntimeError(f"Classe auto-gerada nao encontrada para {node_type}.")
        try:
            w.graph.register_node(cls)
        except NodeRegistrationError:
            pass
        w._auto_registered_types.add(node_type)

    def garantir_tipos_auto_registrados(self, node_types: list[str]) -> None:
        """Registra sob demanda uma lista de tipos auto-gerados."""
        for node_type in node_types:
            self.garantir_no_auto_registrado(node_type)

    def gerar_blocos_auto(self, silent: bool = False) -> None:
        """Gera blocos automaticos dos pacotes stats e ggplot2."""
        w = self._window
        gerador = RBlockGenerator()
        pacotes = ["stats", "ggplot2"]
        falhas: list[str] = []

        for pacote in pacotes:
            try:
                _, classes = gerador.gerar_blocos(pacote)
                self._indexar_classes_auto(pacote, classes)
                w._auto_functions_map[pacote] = self.ler_funcoes_cache(pacote)
                w._auto_loaded_packages.add(pacote)
            except RuntimeError as exc:
                falhas.append(f"{pacote}: {exc}")

        if not silent:
            if falhas:
                QMessageBox.warning(
                    w,
                    w._tr("auto_blocks_title"),
                    w._tr("auto_blocks_partial_fail", details="\n".join(falhas)),
                )
            else:
                QMessageBox.information(
                    w,
                    w._tr("auto_blocks_title"),
                    w._tr("auto_blocks_done"),
                )

        w._block_library_controller.carregar_blocos_sidebar()
        self.atualizar_autocomplete_pacotes(consultar_r=False)
        w.statusBar().showMessage(w._tr("auto_blocks_done"))

    def ler_funcoes_cache(self, pacote: str) -> list[dict]:
        """Le o cache JSON do pacote R para listar funcoes geradas."""
        funcoes = []
        for item in ler_funcoes_cache_auto(pacote):
            if not item.get("name"):
                continue
            funcoes.append(
                {
                    "name": item.get("name"),
                    "title": item.get("title", ""),
                    "category": item.get("category", "Outros"),
                    "args": item.get("args", []),
                    "help": item.get("help", ""),
                }
            )
        return funcoes

    def obter_help_r_cache(self, pacote: str | None, func: str | None) -> str:
        """Retorna help do R apenas do cache local, sem bloquear a interface."""
        w = self._window
        if not pacote or not func:
            return ""
        if not w._r_help_cache:
            w._r_help_cache = carregar_help_cache_local()
        return str(w._r_help_cache.get(f"{pacote}::{func}", "")).strip()

    def solicitar_help_r_em_background(
        self,
        request_key: str,
        pacote: str,
        func: str,
    ) -> None:
        """Carrega o help do R em background para evitar travar a interface."""
        w = self._window
        if w._help_thread is not None and w._help_thread.isRunning():
            return
        thread = QThread(w)
        worker = RHelpWorker(request_key, pacote, func)
        worker.moveToThread(thread)
        thread.started.connect(worker.run)
        worker.finished.connect(self.on_help_r_background_finished, Qt.QueuedConnection)
        worker.failed.connect(self.on_help_r_background_failed, Qt.QueuedConnection)
        worker.finished.connect(thread.quit)
        worker.failed.connect(thread.quit)
        worker.finished.connect(worker.deleteLater)
        worker.failed.connect(worker.deleteLater)
        thread.finished.connect(thread.deleteLater)
        thread.finished.connect(self.on_help_thread_finished, Qt.QueuedConnection)
        w._help_thread = thread
        w._help_worker = worker
        w._help_running_key = request_key
        thread.start()

    @Slot(str, str)
    def on_help_r_background_finished(self, request_key: str, texto: str) -> None:
        """Atualiza a guia de uso quando o help do R termina de carregar."""
        w = self._window
        w._help_last_failed_key = ""
        if texto:
            if not w._r_help_cache:
                w._r_help_cache = carregar_help_cache_local()
            contexto = w._help_request_context or {}
            help_pkg = str(contexto.get("help_pkg") or "")
            help_func = str(contexto.get("help_func") or "")
            if help_pkg and help_func:
                w._r_help_cache[f"{help_pkg}::{help_func}"] = texto
        if request_key != w._help_request_key:
            return
        contexto = w._help_request_context or {}
        w._help_view.setPlainText(
            w._help_controller.montar_texto_dica_bloco(
                str(contexto.get("nome") or ""),
                str(contexto.get("node_type") or ""),
                str(contexto.get("tooltip") or ""),
                list(contexto.get("entradas") or []),
                list(contexto.get("saidas") or []),
                str(contexto.get("exemplo") or ""),
                texto,
                False,
            )
        )

    @Slot(str, str)
    def on_help_r_background_failed(self, request_key: str, _erro: str) -> None:
        """Mantem a guia responsiva mesmo se o help do R falhar."""
        w = self._window
        w._help_last_failed_key = request_key
        if request_key != w._help_request_key:
            return
        contexto = w._help_request_context or {}
        w._help_view.setPlainText(
            w._help_controller.montar_texto_dica_bloco(
                str(contexto.get("nome") or ""),
                str(contexto.get("node_type") or ""),
                str(contexto.get("tooltip") or ""),
                list(contexto.get("entradas") or []),
                list(contexto.get("saidas") or []),
                str(contexto.get("exemplo") or ""),
                "",
                False,
            )
        )

    @Slot()
    def on_help_thread_finished(self) -> None:
        """Libera referencia do thread de help ao final."""
        w = self._window
        w._help_thread = None
        w._help_worker = None
        w._help_running_key = ""

    def obter_help_r(self, pacote: str | None, func: str | None) -> str:
        """Obtem resumo do help() do R com cache local."""
        w = self._window
        cache = self.obter_help_r_cache(pacote, func)
        if cache:
            return cache
        try:
            resumo = buscar_help_r_sync(pacote, func)
        except Exception:
            return ""
        if resumo:
            if not w._r_help_cache:
                w._r_help_cache = carregar_help_cache_local()
            w._r_help_cache[f"{pacote}::{func}"] = resumo
        return resumo

    def atualizar_autocomplete_pacotes(self, consultar_r: bool = False) -> None:
        """Atualiza o autocomplete da busca de pacotes."""
        w = self._window
        cache_dir = obter_diretorio_cache_auto_generator()
        pacotes: list[str] = []
        if cache_dir.exists():
            for item in cache_dir.glob("*.json"):
                pacotes.append(item.stem)
        if consultar_r and not w._installed_packages:
            try:
                w._installed_packages = sorted(
                    RBlockGenerator().listar_pacotes_instalados_com_versao().keys()
                )
            except RuntimeError:
                w._installed_packages = []
        w._installed_packages_set = set(w._installed_packages)
        pacotes += list(w._installed_packages)
        pacotes += [
            "stats",
            "ggplot2",
            "graphics",
            "grDevices",
            "stats4",
            "MASS",
            "survival",
            "boot",
            "dplyr",
            "tidyr",
            "vegan",
            "lme4",
        ]
        pacotes = sorted({pacote for pacote in pacotes if pacote})
        if hasattr(w, "_package_model"):
            w._package_model.setStringList(pacotes)

    def sincronizar_blocos_auto_com_pacotes(self, force: bool = False) -> None:
        """Sincroniza blocos auto-gerados com o estado real dos pacotes R."""
        w = self._window
        agora = time.monotonic()
        if not force and (agora - w._last_package_sync_ts) < 120.0:
            return
        if w._package_sync_thread is not None and w._package_sync_thread.isRunning():
            w._pending_package_sync_force = w._pending_package_sync_force or force
            return

        w._last_package_sync_ts = agora
        thread = QThread(w)
        worker = PackageSyncWorker(list(w._auto_loaded_packages), force=force)
        worker.moveToThread(thread)
        thread.started.connect(worker.run)
        worker.finished.connect(self.on_package_sync_finished, Qt.QueuedConnection)
        worker.failed.connect(self.on_package_sync_failed, Qt.QueuedConnection)
        worker.finished.connect(thread.quit)
        worker.failed.connect(thread.quit)
        worker.finished.connect(worker.deleteLater)
        worker.failed.connect(worker.deleteLater)
        thread.finished.connect(thread.deleteLater)
        thread.finished.connect(self.on_package_sync_thread_finished, Qt.QueuedConnection)
        w._package_sync_thread = thread
        w._package_sync_worker = worker
        w.statusBar().showMessage(w._tr("sync_packages_background"))
        thread.start()

    @Slot(object)
    def on_package_sync_finished(self, payload: object) -> None:
        """Aplica na UI o resultado da sincronizacao feita em background."""
        w = self._window
        dados = payload if isinstance(payload, dict) else {}
        installed_map = dados.get("installed_map", {}) if isinstance(dados, dict) else {}
        removidos = dados.get("removed_packages", []) if isinstance(dados, dict) else []
        classes_map = dados.get("classes_map", {}) if isinstance(dados, dict) else {}
        functions_map = dados.get("functions_map", {}) if isinstance(dados, dict) else {}
        falhas = dados.get("failures", []) if isinstance(dados, dict) else []

        w._installed_packages = sorted(installed_map.keys())
        w._installed_packages_set = set(w._installed_packages)

        alterado = False
        for pacote in removidos:
            if pacote in w._auto_functions_map or pacote in w._auto_loaded_packages:
                w._auto_functions_map.pop(pacote, None)
                w._auto_loaded_packages.discard(pacote)
                alterado = True

        for pacote, classes in classes_map.items():
            self._indexar_classes_auto(pacote, classes)
            funcoes = functions_map.get(pacote, [])
            if w._auto_functions_map.get(pacote) != funcoes:
                w._auto_functions_map[pacote] = funcoes
                alterado = True
            w._auto_loaded_packages.add(pacote)

        if alterado:
            w._block_library_controller.carregar_blocos_sidebar()
        self.atualizar_autocomplete_pacotes(consultar_r=False)

        if falhas and hasattr(w, "_log_view"):
            for falha in falhas:
                w._log_view.appendPlainText(f"[PACOTES] {falha}")
        w.statusBar().showMessage(w._tr("sync_packages_done"))

    @Slot(str)
    def on_package_sync_failed(self, erro: str) -> None:
        """Registra falha de sincronizacao sem travar a interface."""
        w = self._window
        if hasattr(w, "_log_view") and erro:
            w._log_view.appendPlainText(f"[PACOTES][ERRO] {erro}")
        w.statusBar().showMessage(w._tr("sync_packages_fail"))

    @Slot()
    def on_package_sync_thread_finished(self) -> None:
        """Libera thread de sincronizacao e processa nova solicitacao pendente."""
        w = self._window
        w._package_sync_thread = None
        w._package_sync_worker = None
        if w._pending_package_sync_force:
            force = w._pending_package_sync_force
            w._pending_package_sync_force = False
            self.sincronizar_blocos_auto_com_pacotes(force=force)

    def garantir_pacote_r_instalado(self, pacote: str) -> bool:
        """Garante que o pacote R esteja instalado antes de gerar blocos."""
        w = self._window
        pacote = (pacote or "").strip()
        if not pacote:
            return False
        instalados = w._r_runtime_service.atualizar_lista_pacotes_instalados()
        if pacote in instalados:
            return True
        resp = QMessageBox.question(
            w,
            w._tr("packages_title"),
            w._tr("package_not_installed_prompt", package=pacote),
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.Yes,
        )
        if resp != QMessageBox.Yes:
            return False
        ok, msg = w._r_runtime_service.instalar_pacotes_ausentes([pacote])
        if msg and hasattr(w, "_log_view"):
            w._log_view.appendPlainText(msg)
        if not ok:
            QMessageBox.critical(
                w,
                w._tr("packages_title"),
                msg or w._tr("package_install_fail", package=pacote),
            )
            return False
        return True

    def carregar_pacote(self, pacote: str, force: bool = False) -> None:
        """Carrega blocos de um pacote com opcao de reescanear cache."""
        w = self._window
        pacote = (pacote or "").strip()
        if not pacote:
            return
        if not self.garantir_pacote_r_instalado(pacote):
            return
        gerador = RBlockGenerator()
        try:
            _, classes = gerador.gerar_blocos(pacote, force=force)
            self._indexar_classes_auto(pacote, classes)
            w._auto_functions_map[pacote] = self.ler_funcoes_cache(pacote)
            w._auto_loaded_packages.add(pacote)
            w._block_library_controller.carregar_blocos_sidebar()
            self.atualizar_autocomplete_pacotes()
            acao = "regerado" if force else "carregado"
            w.statusBar().showMessage(
                w._tr("package_action_success", package=pacote, action=acao)
            )
        except (RuntimeError, NodeRegistrationError) as exc:
            QMessageBox.critical(w, w._tr("packages_title"), str(exc))

    def carregar_pacote_busca(self) -> None:
        """Carrega o pacote digitado na caixa de busca."""
        w = self._window
        pacote = w._package_search.text().strip()
        if pacote:
            self.carregar_pacote(pacote, force=False)

    def carregar_pacote_dialog(self) -> None:
        """Abre um dialogo simples para carregar pacote R."""
        w = self._window
        pacote, ok = QInputDialog.getText(
            w,
            w._tr("load_package"),
            w._tr("package_name_prompt"),
        )
        if not ok:
            return
        pacote = pacote.strip()
        if not pacote:
            return
        w._package_search.setText(pacote)
        self.carregar_pacote_busca()

    def regerar_pacote_dialog(self) -> None:
        """Reescaneia um pacote e atualiza cache/classes."""
        w = self._window
        pacote, ok = QInputDialog.getText(
            w,
            w._tr("packages_title"),
            w._tr("package_rescan_prompt"),
        )
        if not ok:
            return
        pacote = (pacote or "").strip()
        if not pacote:
            return
        w._package_search.setText(pacote)
        self.carregar_pacote(pacote, force=True)

    def remover_cache_pacote_dialog(self) -> None:
        """Remove o cache JSON de um pacote e limpa sua biblioteca lateral."""
        w = self._window
        pacote, ok = QInputDialog.getText(
            w,
            w._tr("packages_title"),
            w._tr("package_name_prompt"),
        )
        if not ok:
            return
        pacote = (pacote or "").strip()
        if not pacote:
            return
        cache_path = obter_diretorio_cache_auto_generator() / f"{pacote}.json"
        try:
            if cache_path.exists():
                cache_path.unlink()
            w._auto_functions_map.pop(pacote, None)
            w._auto_loaded_packages.discard(pacote)
            w._block_library_controller.carregar_blocos_sidebar()
            self.atualizar_autocomplete_pacotes()
            w.statusBar().showMessage(
                w._tr("package_cache_removed", package=pacote)
            )
        except Exception as exc:
            QMessageBox.critical(w, w._tr("packages_title"), str(exc))

    def inicializar_pacotes_padrao(self) -> None:
        """Carrega pacotes estatisticos/probabilisticos padrao via cache ou scan."""
        w = self._window
        gerador = RBlockGenerator()
        pacotes = [
            "stats",
            "stats4",
            "graphics",
            "grDevices",
            "MASS",
            "survival",
            "boot",
            "vegan",
            "lme4",
        ]
        for pacote in pacotes:
            try:
                _, classes = gerador.carregar_blocos_do_cache(pacote)
                self._indexar_classes_auto(pacote, classes)
                w._auto_functions_map[pacote] = self.ler_funcoes_cache(pacote)
                w._auto_loaded_packages.add(pacote)
            except RuntimeError:
                try:
                    _, classes = gerador.gerar_blocos(pacote)
                    self._indexar_classes_auto(pacote, classes)
                    w._auto_functions_map[pacote] = self.ler_funcoes_cache(pacote)
                    w._auto_loaded_packages.add(pacote)
                except RuntimeError:
                    continue
        w._block_library_controller.carregar_blocos_sidebar()
        w._installed_packages = sorted(set(w._installed_packages) | w._auto_loaded_packages)
        w._installed_packages_set = set(w._installed_packages)
        self.atualizar_autocomplete_pacotes(consultar_r=False)
