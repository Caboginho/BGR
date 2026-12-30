"""
Autor: George Silva Alves
Data: 14/03/2026
Descricao: Blocos base para o editor NodeGraphQt do StatBlocks.
"""

from __future__ import annotations

import sys
from typing import Any
from pathlib import Path


def _garantir_distutils() -> None:
    """Cria um distutils minimo quando nao existe no Python atual."""
    try:
        import distutils.version  # noqa: F401
        return
    except ModuleNotFoundError:
        pass

    import re
    import sys
    import types

    class LooseVersion:
        """Implementacao minima de LooseVersion para comparacoes legadas."""

        _component_re = re.compile(r"(\\d+|[a-z]+|\\.)", re.I)

        def __init__(self, vstring: str | None = None) -> None:
            self.vstring = ""
            self.version: list[Any] = []
            if vstring is not None:
                self.parse(vstring)

        def parse(self, vstring: str) -> None:
            self.vstring = vstring
            parts = [
                part
                for part in self._component_re.split(vstring)
                if part and part != "."
            ]
            parsed: list[Any] = []
            for part in parts:
                try:
                    parsed.append(int(part))
                except ValueError:
                    parsed.append(part.lower())
            self.version = parsed

        def __repr__(self) -> str:
            return f"LooseVersion ('{self.vstring}')"

        def __str__(self) -> str:
            return self.vstring

        def _cmp(self, other: object) -> int | NotImplemented:
            if isinstance(other, str):
                other = LooseVersion(other)
            if not isinstance(other, LooseVersion):
                return NotImplemented
            if self.version == other.version:
                return 0
            return -1 if self.version < other.version else 1

        def __eq__(self, other: object) -> bool:
            result = self._cmp(other)
            if result is NotImplemented:
                return False
            return result == 0

        def __lt__(self, other: object) -> bool:
            result = self._cmp(other)
            if result is NotImplemented:
                return False
            return result < 0

        def __le__(self, other: object) -> bool:
            result = self._cmp(other)
            if result is NotImplemented:
                return False
            return result <= 0

        def __gt__(self, other: object) -> bool:
            result = self._cmp(other)
            if result is NotImplemented:
                return False
            return result > 0

        def __ge__(self, other: object) -> bool:
            result = self._cmp(other)
            if result is NotImplemented:
                return False
            return result >= 0

    distutils_module = types.ModuleType("distutils")
    version_module = types.ModuleType("distutils.version")
    version_module.LooseVersion = LooseVersion
    distutils_module.version = version_module

    sys.modules.setdefault("distutils", distutils_module)
    sys.modules.setdefault("distutils.version", version_module)


_garantir_distutils()

from NodeGraphQt import BaseNode


class BaseBlock(BaseNode):
    """No base com helpers para validacao de parametros."""

    __identifier__ = "statblocks"
    ARG_PROPERTY_MAP: dict[str, str] = {}

    def _resolver_nome_propriedade(self, prop: str) -> str:
        """Traduz nomes logicos de parametros para a chave interna do widget."""
        try:
            return str(getattr(self, "ARG_PROPERTY_MAP", {}).get(prop, prop))
        except Exception:
            return str(prop)

    def get_texto(self, prop: str) -> str:
        """Obtem um texto de propriedade de forma segura."""
        prop = self._resolver_nome_propriedade(prop)
        if hasattr(self, "get_property"):
            value = self.get_property(prop)
        else:
            props = getattr(self, "properties", lambda: {})()
            value = props.get(prop)
        return str(value or "").strip()

    def set_property(self, name: str, value: Any, push_undo: bool = True):  # type: ignore[override]
        """Mantem compatibilidade entre nomes logicos e chaves internas."""
        name = self._resolver_nome_propriedade(name)
        return super().set_property(name, value, push_undo=push_undo)

    def get_widget(self, name: str):  # type: ignore[override]
        """Retorna widget de propriedade respeitando aliases de argumentos."""
        name = self._resolver_nome_propriedade(name)
        return super().get_widget(name)

    def exigir_texto(self, prop: str, rotulo: str) -> str:
        """Garante que o campo foi preenchido, senao lanca erro."""
        value = self.get_texto(prop)
        if not value:
            raise ValueError(f"Parametro obrigatorio: {rotulo}")
        return value

    def normalizar_caminho_r(self, valor: str) -> str:
        """
        Normaliza caminhos para uso seguro no R.

        - Converte barras invertidas para barras normais.
        - Se o usuario informar apenas o nome do arquivo, tenta primeiro a
          pasta `dados_usuario/data/` ao lado do executavel.
        - Se nao encontrar, tenta a pasta `data/` da aplicacao.
        """
        texto = (valor or "").strip()
        if not texto:
            return texto
        # Nao altera URLs.
        if "://" in texto:
            return texto
        base_exec = Path(sys.executable).resolve().parent if getattr(sys, "frozen", False) else Path.cwd()
        # Se for apenas nome do arquivo, tenta resolver em pastas padrao.
        if "/" not in texto and "\\" not in texto and ":" not in texto and not texto.startswith("~"):
            candidatos = [
                base_exec / "dados_usuario" / "data" / texto,
                base_exec / "data" / texto,
                Path("data") / texto,
            ]
            for candidato in candidatos:
                if candidato.exists():
                    texto = str(candidato.resolve())
                    break
            else:
                texto = str(Path("data") / texto)
        return texto.replace("\\", "/")

    def generate_r_code(self, inputs: dict[str, str], outputs: dict[str, str]) -> str:
        """Wrapper padrao para gerar codigo R usando a API esperada."""
        # Delegamos para o metodo antigo `generate_r` por compatibilidade.
        if not hasattr(self, "generate_r"):
            raise ValueError("Bloco sem implementacao de generate_r.")
        return self.generate_r(inputs, outputs)


class PlotBlock(BaseBlock):
    """No de plotagem. Usado para detectar saida grafica."""

    IS_PLOT_NODE = True
