"""
Autor: George Silva Alves
Data: 22/03/2026
Descricao: Centraliza mensagens, interpretacoes e acoes auxiliares de resultados do BGR.
"""

from __future__ import annotations

from PySide6.QtWidgets import QMessageBox

from statblocks.ui import ManualWindow


class ResultsController:
    """Controla mensagens explicativas e interfaces auxiliares de resultados."""

    def __init__(self, window) -> None:
        self._window = window

    def mostrar_erro_assistido(self, erro: str) -> None:
        """Mostra uma explicacao amigavel do erro no guia de uso."""
        w = self._window
        if not hasattr(w, "_help_view"):
            return
        explicacao = self.explicar_erro(erro)
        if not explicacao:
            return
        texto_atual = w._help_view.toPlainText()
        bloco = [
            "",
            "Erro detectado:",
            erro.strip(),
            "",
            "Explicacao assistida:",
            explicacao,
        ]
        w._help_view.setPlainText(texto_atual + "\n" + "\n".join(bloco))

    def mostrar_erros_pipeline(self, erros: list[str]) -> None:
        """Mostra erros de validacao do pipeline na interface."""
        w = self._window
        mensagem = "\n".join(erros)
        w.statusBar().showMessage(w._tr("pipeline_errors_status"))
        QMessageBox.warning(w, w._tr("pipeline_errors_title"), mensagem)
        self.mostrar_erro_assistido(mensagem)

    def mostrar_explicacao_estatistica(self, logs_texto: str) -> None:
        """Mostra interpretacao estatistica automatica na guia de uso."""
        w = self._window
        if not hasattr(w, "_help_view"):
            return
        explicacao = w._stats_explainer.explain(logs_texto)
        if not explicacao:
            return
        texto_atual = w._help_view.toPlainText()
        bloco = [
            "",
            explicacao,
        ]
        w._help_view.setPlainText(texto_atual + "\n" + "\n".join(bloco))

    def handle_node_selected(self, node) -> None:
        """Coordena a selecao de um bloco e a atualizacao do contexto visual."""
        w = self._window
        w._properties_controller.sincronizar_no_no_painel_propriedades(node)
        node_type = w._node_registry_service.tipo_no(node)
        if node_type:
            help_info = w._auto_node_info.get(node_type, {})
            w._help_controller.mostrar_dica_bloco(
                node_type,
                w._node_presentation_service.nome_exibicao_no(node),
                "",
                node=node,
                help_pkg=help_info.get("package"),
                help_func=help_info.get("func"),
            )
        w._data_context_service.atualizar_combos_para_no(node)
        w._data_context_service.autofill_plot_params(node)
        if w._is_active:
            w._preview_service.sincronizar_preview_com_selecao(node)

    def handle_node_selection_changed(self, selected_nodes) -> None:
        """Sincroniza o contexto inferior quando a selecao do canvas muda."""
        w = self._window
        if not w._is_active or not selected_nodes:
            return
        self._window._preview_service.sincronizar_preview_com_selecao(selected_nodes[0])

    def explicar_erro(self, erro: str) -> str:
        """Gera explicacao simples para erros comuns do R ou do pipeline."""
        e = (erro or "").lower()
        if "cannot open the connection" in e or "nao encontrado" in e:
            return (
                "O arquivo de entrada nao foi encontrado ou o caminho esta invalido. "
                "Use caminhos como data/arquivo.csv e evite barras invertidas."
            )
        if "need finite 'xlim' values" in e or "nas introduced by coercion" in e:
            return (
                "O grafico recebeu colunas nao numericas em um eixo que exige numeros. "
                "Escolha colunas numericas para X/Y."
            )
        if "object" in e and "not found" in e:
            return (
                "Uma coluna informada nao existe na tabela. "
                "Verifique o nome exatamente como aparece na tabela."
            )
        if "could not find function" in e:
            return (
                "A funcao nao foi encontrada. O pacote R pode nao estar carregado "
                "ou instalado."
            )
        if "subscript out of bounds" in e:
            return (
                "Uma coluna informada nao existe ou esta fora do intervalo. "
                "Verifique os nomes e a selecao de colunas."
            )
        return ""

    def abrir_manual(self) -> None:
        """Abre o manual em uma janela flutuante."""
        w = self._window
        if w._manual_window is None:
            w._manual_window = ManualWindow(w)
        w._manual_window.set_language(w._ui_language)
        w._manual_window.show()
        w._manual_window.raise_()
        w._manual_window.activateWindow()

    def mostrar_sobre(self) -> None:
        """Mostra informacoes sobre o projeto."""
        w = self._window
        QMessageBox.information(
            w,
            w._tr("about_title"),
            "BGR - Block Graphic R.\n"
            "Autor: George Silva Alves",
        )
