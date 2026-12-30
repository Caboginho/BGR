"""
Autor: George Silva Alves
Data: 14/03/2026
Descricao: Compatibilidade para ausencia de distutils.
"""

from __future__ import annotations

from typing import Any


def ensure_distutils() -> None:
    """Provide a minimal distutils.version.LooseVersion when distutils is missing."""
    try:
        import distutils.version  # noqa: F401
        return
    except ModuleNotFoundError:
        pass

    import re
    import sys
    import types

    class LooseVersion:
        """Minimal LooseVersion implementation for legacy comparisons."""

        _component_re = re.compile(r"(\d+|[a-z]+|\.)", re.I)

        def __init__(self, vstring: str | None = None) -> None:
            self.vstring = ""
            self.version: list[Any] = []
            if vstring is not None:
                self.parse(vstring)

        def parse(self, vstring: str) -> None:
            self.vstring = vstring
            components = [
                part
                for part in self._component_re.split(vstring)
                if part and part != "."
            ]
            parsed: list[Any] = []
            for part in components:
                try:
                    parsed.append(int(part))
                except ValueError:
                    parsed.append(part.lower())
            self.version = parsed

        def __repr__(self) -> str:  # pragma: no cover - debug repr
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
