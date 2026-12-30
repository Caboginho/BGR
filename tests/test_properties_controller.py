"""
Autor: George Silva Alves
Data: 24/03/2026
Descricao: Testes de regressao para desempenho do painel de propriedades.
"""

from __future__ import annotations

import unittest

from statblocks.controllers.properties_controller import PropertiesController


class _FakeNode:
    id = "node-1"


class _FakeEditor:
    def __init__(self) -> None:
        self._bgr_context_signature = None
        self.updates_enabled = []

    def get_all_property_widgets(self):
        return []

    def setUpdatesEnabled(self, enabled: bool) -> None:
        self.updates_enabled.append(enabled)


class _FakePropWidget:
    def __init__(self) -> None:
        self.editor = _FakeEditor()
        self.add_count = 0
        self.updates_enabled = []

    def add_node(self, node) -> None:
        self.add_count += 1

    def get_property_editor_widget(self, node):
        return self.editor

    def setUpdatesEnabled(self, enabled: bool) -> None:
        self.updates_enabled.append(enabled)


class _FakeDataContextService:
    def perfil_colunas_contexto(self, node):
        return None


class _FakeNodeRegistryService:
    def tipo_no(self, node):
        return "statblocks.FakeNode"


class _FakeBootstrapManager:
    def instalar_filtro_combo(self, widget) -> None:
        return None


class _FakeWindow:
    def __init__(self) -> None:
        self._prop_widget = _FakePropWidget()
        self._data_context_service = _FakeDataContextService()
        self._node_registry_service = _FakeNodeRegistryService()
        self._nodegraph_bootstrap_manager = _FakeBootstrapManager()
        self._ui_language = "pt-BR"


class TestPropertiesController(unittest.TestCase):
    """Valida otimizacoes do painel para evitar reconstrucoes desnecessarias."""

    def test_mesmo_no_nao_reconstrui_painel_duas_vezes(self) -> None:
        window = _FakeWindow()
        controller = PropertiesController(window)
        node = _FakeNode()

        controller.sincronizar_no_no_painel_propriedades(node)
        controller.sincronizar_no_no_painel_propriedades(node)

        self.assertEqual(window._prop_widget.add_count, 1)
        self.assertEqual(window._prop_widget.updates_enabled, [False, True])


if __name__ == "__main__":
    unittest.main()
