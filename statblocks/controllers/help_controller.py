"""
Autor: George Silva Alves
Data: 22/03/2026
Descricao: Centraliza a guia de uso, dicas de interface e integracao com help do R.
"""

from __future__ import annotations

from PySide6.QtCore import QTimer


class HelpController:
    """Controla a exibicao de dicas, exemplos e help contextual do R."""

    def __init__(self, window) -> None:
        self._window = window
        self._help_request_timer = QTimer(window)
        self._help_request_timer.setSingleShot(True)
        self._help_request_timer.setInterval(120)
        self._help_request_timer.timeout.connect(self._executar_help_r_pendente)
        self._pending_help_args: tuple[str, str, str] | None = None

    def aplicar_dicas_interface(self) -> None:
        """Define dicas sobre a interface principal."""
        w = self._window
        w._search_input.setToolTip("Digite termos para filtrar blocos.")
        w._blocks_list.setToolTip("Lista de blocos disponiveis.")
        if hasattr(w, "_package_search"):
            w._package_search.setToolTip("Digite o nome do pacote R e pressione Enter.")
        if hasattr(w, "_package_button"):
            w._package_button.setToolTip("Carrega os blocos do pacote informado.")

    def mostrar_dica_bloco(
        self,
        node_type: str,
        nome: str,
        tooltip: str,
        node: object | None = None,
        help_pkg: str | None = None,
        help_func: str | None = None,
    ) -> None:
        """Mostra dica detalhada no painel fixo."""
        w = self._window
        if not hasattr(w, "_help_view"):
            return
        if not tooltip and node_type in w._node_help_map:
            tooltip = w._node_help_map.get(node_type, "")
        entradas, saidas = self.io_descricao(node_type, node)
        exemplo = w._examples_service.exemplo_pratico(node_type)
        w._help_request_context = {
            "node_type": node_type,
            "nome": nome,
            "tooltip": tooltip,
            "entradas": entradas,
            "saidas": saidas,
            "exemplo": exemplo,
            "help_pkg": help_pkg,
            "help_func": help_func,
        }
        request_key = f"{node_type}|{help_pkg or ''}|{help_func or ''}|{nome}"
        w._help_request_key = request_key

        help_texto = w._package_service.obter_help_r_cache(help_pkg, help_func) if help_func else ""
        carregando_help = bool(help_func and not help_texto)
        w._help_view.setPlainText(
            self.montar_texto_dica_bloco(
                nome,
                node_type,
                tooltip,
                entradas,
                saidas,
                exemplo,
                help_texto,
                carregando_help,
            )
        )
        if carregando_help and help_pkg and help_func:
            if w._help_running_key == request_key or w._help_last_failed_key == request_key:
                return
            self._pending_help_args = (request_key, help_pkg, help_func)
            self._help_request_timer.start()

    def _executar_help_r_pendente(self) -> None:
        """Dispara a consulta de help do R de forma amortecida."""
        if not self._pending_help_args:
            return
        request_key, pacote, func = self._pending_help_args
        self._pending_help_args = None
        self._window._package_service.solicitar_help_r_em_background(request_key, pacote, func)

    def montar_texto_dica_bloco(
        self,
        nome: str,
        node_type: str,
        tooltip: str,
        entradas: list[str],
        saidas: list[str],
        exemplo: str,
        help_texto: str = "",
        carregando_help: bool = False,
    ) -> str:
        """Monta o texto detalhado da guia de uso."""
        w = self._window
        linhas = [
            f"Bloco: {nome}",
            f"Tipo: {node_type}",
            "",
        ]
        if tooltip:
            linhas.append(f"Dica rapida: {tooltip}")
            linhas.append("")
        if entradas:
            linhas.append("Entradas esperadas:")
            for linha in entradas:
                linhas.append(f"- {linha}")
            linhas.append("")
        if saidas:
            linhas.append("Saidas esperadas:")
            for linha in saidas:
                linhas.append(f"- {linha}")
            linhas.append("")
        if help_texto:
            linhas.append("R Help (resumo):")
            for linha in help_texto.splitlines():
                linhas.append(f"- {linha}")
            linhas.append("")
        elif carregando_help:
            linhas.append("R Help (resumo):")
            linhas.append("- Carregando help do R em background...")
            linhas.append("")
        if exemplo:
            linhas.append("Exemplo pratico (dados em /data):")
            linhas.extend(exemplo.splitlines())
            linhas.append("")
        if "Load" in nome or "load" in node_type.lower():
            linhas.append("Onde colocar os arquivos:")
            linhas.append("- data/: bases distribuidas com o projeto.")
            linhas.append(f"- dados_usuario/data: novas bases do usuario em {w._diretorio_dados_usuario_data()}.")
            linhas.append("- Tambem aceita caminho absoluto completo.")
            linhas.append("")
        linhas.append("Sugestao de uso:")
        linhas.append("- Conecte entradas e saidas conforme o fluxo.")
        linhas.append("- Edite propriedades no painel a direita.")
        return "\n".join(linhas)

    def atualizar_dica_interface(self) -> None:
        """Exibe dica geral de interface no painel de ajuda."""
        w = self._window
        if not hasattr(w, "_help_view"):
            return
        w._help_view.setPlainText(
            "Dica de interface:\n"
            "- Use a busca para filtrar blocos.\n"
            "- Clique em um bloco para ver propriedades.\n"
            "- O painel inferior tem abas de Script e Graficos.\n"
            "- Arquivos de entrada podem ficar em data/ ou em dados_usuario/data/.\n"
            f"- Pasta externa criada ao lado do executavel: {w._diretorio_dados_usuario()}\n"
            "- Blocos de entrada tambem aceitam caminho absoluto completo.\n"
        )

    def io_descricao(self, node_type: str, node: object | None) -> tuple[list[str], list[str]]:
        """Retorna descricao de entradas e saidas para o bloco."""
        return self._window._help_catalog_service.io_descricao(node_type, node)
