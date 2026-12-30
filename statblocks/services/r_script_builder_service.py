"""
Autor: George Silva Alves
Data: 22/03/2026
Descricao: Servico de montagem de script R legivel e artefatos de preview do BGR.
"""

from __future__ import annotations

import re
from pathlib import Path

from statblocks.services.nodegraph_port_service import (
    connected_ports,
    iter_input_ports,
    iter_output_ports,
    port_name,
    port_node,
)


class RScriptBuilderService:
    """Centraliza nomes, comentarios e snippets do script R legivel."""

    def __init__(self, window) -> None:
        self._window = window

    def safe_name(self, value: str) -> str:
        """Normaliza nomes para uso seguro em variaveis R."""
        return "".join(ch if ch.isalnum() else "_" for ch in value).lower()

    def node_script_name(self, node: object) -> str:
        """Retorna um nome humano para uso em variaveis e comentarios do script."""
        try:
            nome_attr = getattr(node, "name", None)
            if callable(nome_attr):
                nome = str(nome_attr() or "").strip()
                if nome:
                    return nome
            if isinstance(nome_attr, str) and nome_attr.strip():
                return nome_attr.strip()
        except Exception:
            pass
        return str(getattr(node, "NODE_NAME", "") or node.__class__.__name__).strip()

    def node_slug(self, node: object) -> str:
        """Normaliza o nome do bloco para virar parte legivel da variavel."""
        return self.safe_name(self.node_script_name(node))

    def readable_port_name(self, port_name: str) -> str:
        """Traduz nomes padrao de porta para algo mais descritivo."""
        language = getattr(self._window, "_ui_language", "pt-BR")
        mapa = {
            "pt-BR": {
                "data": "dados",
                "plot": "grafico",
                "result": "resultado",
                "model": "modelo",
                "left": "entrada_esquerda",
                "right": "entrada_direita",
            },
            "en-US": {
                "data": "data",
                "plot": "plot",
                "result": "result",
                "model": "model",
                "left": "left_input",
                "right": "right_input",
            },
        }
        return mapa.get(language, mapa["pt-BR"]).get(port_name, port_name)

    def port_slug(self, port_name: str) -> str:
        """Normaliza o nome legivel da porta para uso em variavel."""
        return self.safe_name(self.readable_port_name(port_name))

    def assign_output_variables(self, nodes: list[object]) -> dict[object, dict[str, str]]:
        """Cria nomes unicos de variaveis R para cada saida."""
        w = self._window
        language = getattr(w, "_ui_language", "pt-BR")
        prefixo = "etapa" if language == "pt-BR" else "step"
        output_vars: dict[object, dict[str, str]] = {}
        for idx, node in enumerate(nodes, start=1):
            node_vars: dict[str, str] = {}
            nome_no = self.node_slug(node)
            for port in iter_output_ports(node):
                raw_port_name = port_name(port)
                if not raw_port_name:
                    continue
                nome_porta = self.port_slug(raw_port_name)
                node_vars[raw_port_name] = f"{prefixo}_{idx:02d}_{nome_no}_{nome_porta}"
            output_vars[node] = node_vars
        return output_vars

    def preview_step_comment(self, node: object, step_index: int, outputs: dict[str, str]) -> str:
        """Monta comentario curto para deixar o preview legivel no R Script."""
        w = self._window
        nome_no = w._node_presentation_service.nome_exibicao_no(node)
        saidas = ", ".join(self.readable_port_name(porta) for porta in outputs.keys())
        if not saidas:
            saidas = "resultado" if getattr(w, "_ui_language", "pt-BR") == "pt-BR" else "result"
        return (
            f"# {w._tr('preview_step_comment', index=step_index, name=nome_no)}\n"
            f"# {w._tr('preview_step_goal', outputs=saidas)}"
        )

    def preferred_output(
        self,
        node: object,
        output_vars: dict[object, dict[str, str]],
    ) -> str | None:
        """Seleciona a saida mais adequada do no."""
        node_vars = output_vars.get(node, {})
        if "data" in node_vars:
            return node_vars["data"]
        if "result" in node_vars:
            return node_vars["result"]
        if node_vars:
            return next(iter(node_vars.values()))
        return None

    def write_csv_safe_snippet(self, source_var: str, output_csv: Path, tag: str) -> str:
        """Gera trecho R robusto para exportar tabela de preview."""
        w = self._window
        tag_safe = re.sub(r"[^A-Za-z0-9_]+", "_", tag or "preview")
        tmp_var = f"tabela_preview_{tag_safe}"
        return (
            f"# {w._tr('preview_table_comment', name=tag_safe)}\n"
            f"{tmp_var} <- head({source_var}, 200)\n"
            f"if (is.data.frame({tmp_var})) {{\n"
            f"  {tmp_var}[] <- lapply({tmp_var}, function(col) {{\n"
            "    if (is.list(col)) {\n"
            "      vapply(col, function(v) paste(as.character(unlist(v)), collapse='|'), character(1))\n"
            "    } else {\n"
            "      col\n"
            "    }\n"
            "  })\n"
            "}\n"
            f'utils::write.csv({tmp_var}, "{output_csv.as_posix()}", row.names=FALSE)'
        )

    def write_stats_output_snippet(self, source_var: str, output_txt: Path, node_name: str) -> str:
        """Gera trecho R para capturar saida textual de um bloco estatistico."""
        w = self._window
        safe_name = (node_name or "Bloco Estatistico").replace("\\", "/").replace('"', "'")
        bloco_label = w._tr("stats_block_label")
        resumo_label = w._tr("stats_summary_label")
        missing_label = w._tr("stats_missing_output")
        return (
            f"# Registra a saida estatistica do bloco {safe_name} para leitura no painel.\n"
            "utils::capture.output({\n"
            f'  cat("{bloco_label}: {safe_name}\n\n")\n'
            f'  if (exists("{source_var}", inherits=FALSE)) {{\n'
            f"    print({source_var})\n"
            f'    resumo <- tryCatch(summary({source_var}), error=function(e) NULL)\n'
            "    if (!is.null(resumo)) {\n"
            f'      cat("\n{resumo_label}:\n")\n'
            "      print(resumo)\n"
            "    }\n"
            "  } else {\n"
            f'    cat("{missing_label}\n")\n'
            "  }\n"
            f'}}, file="{output_txt.as_posix()}")'
        )

    def collect_detailed_edges(self, nodes: list[object]) -> list[tuple[object, object, str, str]]:
        """Coleta arestas com nomes de portas para resolver entradas."""
        w = self._window
        edges: list[tuple[object, object, str, str]] = []
        for node in nodes:
            for port in iter_input_ports(node):
                target_port = port_name(port)
                for conn in connected_ports(port):
                    source_node = port_node(conn)
                    if source_node is None:
                        continue
                    source_port = port_name(conn)
                    edges.append((source_node, node, source_port, target_port))
        return edges

    def resolve_detailed_inputs(
        self,
        node: object,
        edges: list[tuple[object, object, str, str]],
        output_vars: dict[object, dict[str, str]],
    ) -> dict[str, str]:
        """Resolve entradas com base nas arestas detalhadas."""
        inputs: dict[str, str] = {}
        for src, dst, src_port, dst_port in edges:
            if dst is node:
                src_var = output_vars.get(src, {}).get(src_port)
                if src_var:
                    inputs[dst_port] = src_var
        return inputs
