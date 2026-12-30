"""
Autor: George Silva Alves
Data: 21/03/2026
Descricao: Gerencia a barra de menus principal do BGR.
"""

from __future__ import annotations

from PySide6.QtGui import QAction, QActionGroup, QKeySequence


class MenuBarManager:
    """Centraliza a montagem da barra de menus e menus auxiliares."""

    def __init__(self, window) -> None:
        self._window = window

    def init_menu_bar(self) -> None:
        """Cria a barra de menu principal."""
        w = self._window
        menu = w.menuBar()
        menu.clear()

        menu_arquivo = menu.addMenu(w._tr("file_menu"))
        menu_blocos = menu.addMenu(w._tr("blocks_menu"))
        menu_pacotes = menu.addMenu(w._tr("packages_menu"))
        menu_export = menu.addMenu(w._tr("export_menu"))
        menu_ajuda = menu.addMenu(w._tr("help_menu"))

        acao_novo = QAction("Novo" if w._ui_language == "pt-BR" else "New", w)
        acao_novo.setShortcut(QKeySequence.New)
        acao_novo.triggered.connect(w._project_service.novo_projeto)

        acao_abrir = QAction("Abrir Pipeline" if w._ui_language == "pt-BR" else "Open Pipeline", w)
        acao_abrir.setShortcut(QKeySequence.Open)
        acao_abrir.triggered.connect(w._project_service.abrir_pipeline)

        acao_salvar = QAction("Salvar Pipeline" if w._ui_language == "pt-BR" else "Save Pipeline", w)
        acao_salvar.setShortcut(QKeySequence.Save)
        acao_salvar.triggered.connect(w._project_service.salvar_pipeline)

        acao_salvar_como = QAction(
            "Salvar Pipeline Como" if w._ui_language == "pt-BR" else "Save Pipeline As",
            w,
        )
        acao_salvar_como.setShortcut(QKeySequence.SaveAs)
        acao_salvar_como.triggered.connect(w._project_service.salvar_pipeline_como)

        acao_abrir_dados_usuario = QAction(w._tr("open_user_data_folder"), w)
        acao_abrir_dados_usuario.triggered.connect(w._abrir_pasta_dados_usuario)

        acao_sair = QAction("Sair" if w._ui_language == "pt-BR" else "Exit", w)
        acao_sair.triggered.connect(w.close)

        menu_arquivo.addAction(acao_novo)
        menu_arquivo.addAction(acao_abrir)
        menu_arquivo.addAction(acao_salvar)
        menu_arquivo.addAction(acao_salvar_como)
        menu_arquivo.addSeparator()

        acao_export = QAction(w._tr("export_repro_script"), w)
        acao_export.triggered.connect(w._export_service.exportar_r_reprodutivel)
        acao_export_pacote = QAction(
            "Exportar Pacote Reprodutivel (.zip)"
            if w._ui_language == "pt-BR"
            else "Export Reproducible Package (.zip)",
            w,
        )
        acao_export_pacote.triggered.connect(w._export_service.exportar_pacote_reprodutivel)
        acao_export_rmd = QAction(
            "Exportar RMarkdown Reprodutivel"
            if w._ui_language == "pt-BR"
            else "Export Reproducible RMarkdown",
            w,
        )
        acao_export_rmd.triggered.connect(w._export_service.exportar_rmarkdown_reprodutivel)
        acao_export_imagem = QAction(
            "Exportar Imagem do Pipeline"
            if w._ui_language == "pt-BR"
            else "Export Pipeline Image",
            w,
        )
        acao_export_imagem.triggered.connect(w._export_service.exportar_imagem_pipeline)
        acao_export_png = QAction(w._tr("export_png"), w)
        acao_export_png.triggered.connect(w._export_service.exportar_png_preview)
        acao_export_pdf = QAction(w._tr("export_pdf"), w)
        acao_export_pdf.triggered.connect(w._export_service.exportar_pdf_output)
        acao_export_csv = QAction(w._tr("export_csv"), w)
        acao_export_csv.triggered.connect(w._export_service.exportar_csv_preview)

        menu_arquivo.addAction(acao_export)
        menu_arquivo.addAction(acao_export_pacote)
        menu_arquivo.addAction(acao_export_rmd)
        menu_arquivo.addAction(acao_export_imagem)
        menu_arquivo.addAction(acao_export_png)
        menu_arquivo.addAction(acao_export_pdf)
        menu_arquivo.addAction(acao_export_csv)
        menu_arquivo.addSeparator()
        menu_arquivo.addAction(acao_abrir_dados_usuario)
        menu_arquivo.addSeparator()

        acao_salvar_template = QAction(
            "Salvar Como Template" if w._ui_language == "pt-BR" else "Save as Template",
            w,
        )
        acao_salvar_template.triggered.connect(w._project_service.salvar_template_pipeline)
        acao_abrir_template = QAction(
            "Abrir Template" if w._ui_language == "pt-BR" else "Open Template",
            w,
        )
        acao_abrir_template.triggered.connect(w._project_service.abrir_template_pipeline)
        menu_arquivo.addAction(acao_salvar_template)
        menu_arquivo.addAction(acao_abrir_template)

        submenu_templates_pre = menu_arquivo.addMenu(
            "Templates Pre-definidos" if w._ui_language == "pt-BR" else "Predefined Templates"
        )
        templates_pre = [
            (
                "Template: CSV Completo" if w._ui_language == "pt-BR" else "Template: Full CSV",
                w._examples_service.exemplo_01_csv_completo,
            ),
            (
                "Template: Comparar Grupos"
                if w._ui_language == "pt-BR"
                else "Template: Compare Groups",
                w._examples_service.exemplo_02_comparar_grupos,
            ),
            (
                "Template: Multivariado"
                if w._ui_language == "pt-BR"
                else "Template: Multivariate",
                w._examples_service.exemplo_04_multivariado,
            ),
            ("Template: Pivot + Group", w._examples_service.exemplo_06_pivot_group),
            (
                "Template: Join + Exportacao"
                if w._ui_language == "pt-BR"
                else "Template: Join + Export",
                w._examples_service.exemplo_07_join_export,
            ),
        ]
        for nome_template, fn_template in templates_pre:
            acao_template = QAction(nome_template, w)
            acao_template.triggered.connect(fn_template)
            submenu_templates_pre.addAction(acao_template)

        menu_arquivo.addSeparator()
        menu_arquivo.addAction(acao_sair)

        acao_auto_layout = QAction("Auto Layout", w)
        acao_auto_layout.triggered.connect(w.graph.auto_layout_nodes)
        acao_undo = QAction("Desfazer" if w._ui_language == "pt-BR" else "Undo", w)
        acao_undo.setShortcut(QKeySequence.Undo)
        acao_undo.triggered.connect(lambda: w.graph.undo_stack().undo())
        acao_redo = QAction("Refazer" if w._ui_language == "pt-BR" else "Redo", w)
        acao_redo.setShortcut(QKeySequence.Redo)
        acao_redo.triggered.connect(lambda: w.graph.undo_stack().redo())
        acao_remover = QAction(
            "Remover Selecionados" if w._ui_language == "pt-BR" else "Remove Selected",
            w,
        )
        acao_remover.setShortcut(QKeySequence("Delete"))
        acao_remover.triggered.connect(w._remover_selecionados)

        menu_blocos.addAction(acao_auto_layout)
        menu_blocos.addAction(acao_undo)
        menu_blocos.addAction(acao_redo)
        menu_blocos.addAction(acao_remover)

        acao_gerar = QAction(w._tr("generate_auto_blocks") + " (stats + ggplot2)", w)
        acao_gerar.triggered.connect(w._gerar_blocos_auto)
        acao_carregar = QAction(
            "Carregar Pacote..." if w._ui_language == "pt-BR" else "Load Package...",
            w,
        )
        acao_carregar.triggered.connect(w._package_service.carregar_pacote_dialog)
        acao_regerar = QAction(
            "Reescanear Pacote..." if w._ui_language == "pt-BR" else "Rescan Package...",
            w,
        )
        acao_regerar.triggered.connect(w._package_service.regerar_pacote_dialog)
        acao_remover_cache = QAction(
            "Remover Cache de Pacote..."
            if w._ui_language == "pt-BR"
            else "Remove Package Cache...",
            w,
        )
        acao_remover_cache.triggered.connect(w._package_service.remover_cache_pacote_dialog)
        acao_sincronizar_pacotes = QAction(
            "Sincronizar Pacotes Instalados"
            if w._ui_language == "pt-BR"
            else "Sync Installed Packages",
            w,
        )
        acao_sincronizar_pacotes.triggered.connect(
            lambda: w._package_service.sincronizar_blocos_auto_com_pacotes(force=True)
        )

        menu_pacotes.addAction(acao_gerar)
        menu_pacotes.addAction(acao_carregar)
        menu_pacotes.addAction(acao_regerar)
        menu_pacotes.addAction(acao_remover_cache)
        menu_pacotes.addAction(acao_sincronizar_pacotes)

        submenu_backend = menu_export.addMenu(
            "Backend de Execucao R" if w._ui_language == "pt-BR" else "R Execution Backend"
        )
        grupo_backend = QActionGroup(w)
        grupo_backend.setExclusive(True)
        w._acao_backend_auto = QAction("Auto", w, checkable=True)
        w._acao_backend_rscript = QAction("Rscript", w, checkable=True)
        w._acao_backend_rpy2 = QAction("rpy2", w, checkable=True)
        for acao in (w._acao_backend_auto, w._acao_backend_rscript, w._acao_backend_rpy2):
            grupo_backend.addAction(acao)
            submenu_backend.addAction(acao)
        w._acao_backend_auto.triggered.connect(lambda: w._r_runtime_service.definir_backend_r("auto"))
        w._acao_backend_rscript.triggered.connect(lambda: w._r_runtime_service.definir_backend_r("rscript"))
        w._acao_backend_rpy2.triggered.connect(lambda: w._r_runtime_service.definir_backend_r("rpy2"))
        w._r_runtime_service.atualizar_menu_backend_r()

        acao_executar = QAction(
            "Executar Pipeline (Run)" if w._ui_language == "pt-BR" else "Run Pipeline",
            w,
        )
        acao_executar.setShortcut(QKeySequence("Ctrl+R"))
        acao_executar.triggered.connect(w._run_pipeline_clicked)

        acao_executar_ate = QAction(
            "Executar ate o No Selecionado"
            if w._ui_language == "pt-BR"
            else "Run to Selected Node",
            w,
        )
        acao_executar_ate.setShortcut(QKeySequence("Ctrl+Shift+R"))
        acao_executar_ate.triggered.connect(w._executar_pipeline_ate_no_selecionado)

        acao_pause = QAction("Pause Pipeline" if w._ui_language == "pt-BR" else "Pause Pipeline", w)
        acao_pause.triggered.connect(w._pause_pipeline)

        acao_stop = QAction("Stop Pipeline" if w._ui_language == "pt-BR" else "Stop Pipeline", w)
        acao_stop.triggered.connect(w._stop_pipeline)

        menu_export.addAction(acao_executar)
        menu_export.addAction(acao_executar_ate)
        menu_export.addAction(acao_pause)
        menu_export.addAction(acao_stop)
        menu_export.addSeparator()
        menu_export.addAction(acao_export)
        menu_export.addAction(acao_export_pacote)
        menu_export.addAction(acao_export_rmd)
        menu_export.addAction(acao_export_imagem)
        menu_export.addAction(acao_export_png)
        menu_export.addAction(acao_export_pdf)
        menu_export.addAction(acao_export_csv)

        acao_sobre = QAction(w._tr("about"), w)
        acao_sobre.triggered.connect(w._results_controller.mostrar_sobre)
        menu_ajuda.addAction(acao_sobre)

        acao_manual = QAction(w._tr("manual"), w)
        acao_manual.setShortcut(QKeySequence("F1"))
        acao_manual.triggered.connect(w._results_controller.abrir_manual)
        menu_ajuda.addAction(acao_manual)

        submenu_exemplos_ajuda = menu_ajuda.addMenu(
            "Exemplos" if w._ui_language == "pt-BR" else "Examples"
        )
        w._examples_service.popular_menu_exemplos(submenu_exemplos_ajuda)

        submenu_idioma = menu_ajuda.addMenu(w._tr("languages_menu"))
        grupo_idioma = QActionGroup(w)
        grupo_idioma.setExclusive(True)
        w._acao_idioma_pt = QAction(w._tr("language_pt"), w, checkable=True)
        w._acao_idioma_en = QAction(w._tr("language_en"), w, checkable=True)
        w._acao_idioma_pt.setChecked(w._ui_language == "pt-BR")
        w._acao_idioma_en.setChecked(w._ui_language == "en-US")
        w._acao_idioma_pt.triggered.connect(lambda: w._definir_idioma("pt-BR"))
        w._acao_idioma_en.triggered.connect(lambda: w._definir_idioma("en-US"))
        for acao in (w._acao_idioma_pt, w._acao_idioma_en):
            grupo_idioma.addAction(acao)
            submenu_idioma.addAction(acao)

        submenu_didatico = menu_ajuda.addMenu(w._tr("didactic_mode"))
        grupo_didatico = QActionGroup(w)
        grupo_didatico.setExclusive(True)
        w._acao_modo_blocos = QAction("Blocos" if w._ui_language == "pt-BR" else "Blocks", w, checkable=True)
        w._acao_modo_hibrido = QAction("Hibrido" if w._ui_language == "pt-BR" else "Hybrid", w, checkable=True)
        w._acao_modo_codigo = QAction("Codigo" if w._ui_language == "pt-BR" else "Code", w, checkable=True)
        w._acao_modo_explicacao = QAction(
            "Explicacao" if w._ui_language == "pt-BR" else "Explanation",
            w,
            checkable=True,
        )
        for acao in (
            w._acao_modo_blocos,
            w._acao_modo_hibrido,
            w._acao_modo_codigo,
            w._acao_modo_explicacao,
        ):
            grupo_didatico.addAction(acao)
            submenu_didatico.addAction(acao)
        w._acao_modo_blocos.triggered.connect(lambda: w._didactic_mode_controller.definir_modo_didatico("blocos"))
        w._acao_modo_hibrido.triggered.connect(lambda: w._didactic_mode_controller.definir_modo_didatico("hibrido"))
        w._acao_modo_codigo.triggered.connect(lambda: w._didactic_mode_controller.definir_modo_didatico("codigo"))
        w._acao_modo_explicacao.triggered.connect(lambda: w._didactic_mode_controller.definir_modo_didatico("explicacao"))

        submenu_tema = menu_ajuda.addMenu(w._tr("theme"))
        w._acao_tema_claro = QAction(w._tr("light"), w, checkable=True)
        w._acao_tema_escuro = QAction(w._tr("dark"), w, checkable=True)
        grupo_tema = QActionGroup(w)
        grupo_tema.setExclusive(True)
        for acao in (w._acao_tema_claro, w._acao_tema_escuro):
            grupo_tema.addAction(acao)
            submenu_tema.addAction(acao)
        w._acao_tema_claro.triggered.connect(lambda: w._definir_tema("claro"))
        w._acao_tema_escuro.triggered.connect(lambda: w._definir_tema("escuro"))

        acao_fonte_mais = QAction(w._tr("font_more"), w)
        acao_fonte_menos = QAction(w._tr("font_less"), w)
        acao_fonte_mais.triggered.connect(lambda: w._ajustar_fonte_interface(1))
        acao_fonte_menos.triggered.connect(lambda: w._ajustar_fonte_interface(-1))
        menu_ajuda.addAction(acao_fonte_mais)
        menu_ajuda.addAction(acao_fonte_menos)

        acao_salvar_layout = QAction(
            "Salvar Layout Atual" if w._ui_language == "pt-BR" else "Save Current Layout",
            w,
        )
        acao_restaurar_layout = QAction(
            "Restaurar Layout Salvo"
            if w._ui_language == "pt-BR"
            else "Restore Saved Layout",
            w,
        )
        acao_reset_layout = QAction(
            "Resetar Layout" if w._ui_language == "pt-BR" else "Reset Layout",
            w,
        )
        acao_salvar_layout.triggered.connect(w._salvar_layout_ui)
        acao_restaurar_layout.triggered.connect(w._restaurar_layout_ui)
        acao_reset_layout.triggered.connect(w._resetar_layout_ui)
        menu_arquivo.insertSeparator(acao_sair)
        menu_arquivo.insertAction(acao_sair, acao_salvar_layout)
        menu_arquivo.insertAction(acao_sair, acao_restaurar_layout)
        menu_arquivo.insertAction(acao_sair, acao_reset_layout)
