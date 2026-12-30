"""
Autor: George Silva Alves
Data: 24/03/2026
Descricao: Utilitarios compartilhados de portas e conexoes do NodeGraphQt.
"""

from __future__ import annotations


def port_connected(port: object) -> bool:
    """Indica se uma porta possui conexoes ativas."""
    if hasattr(port, "connected_ports"):
        return bool(port.connected_ports())
    if hasattr(port, "connections"):
        return bool(port.connections())
    return False


def connected_ports(port: object):
    """Retorna a lista de conexoes de uma porta."""
    if hasattr(port, "connected_ports"):
        return port.connected_ports()
    if hasattr(port, "connections"):
        return port.connections()
    return []


def port_node(port: object):
    """Retorna o no associado a uma porta."""
    if hasattr(port, "node"):
        return port.node()
    if hasattr(port, "get_node"):
        return port.get_node()
    return None


def port_name(port: object) -> str:
    """Retorna o nome logico de uma porta com compatibilidade entre APIs."""
    name_attr = getattr(port, "name", None)
    if callable(name_attr):
        try:
            value = name_attr()
            if isinstance(value, str):
                return value
        except Exception:
            return ""
    if isinstance(name_attr, str):
        return name_attr
    if hasattr(port, "get_name"):
        try:
            value = port.get_name()
            if isinstance(value, str):
                return value
        except Exception:
            return ""
    return ""


def iter_input_ports(node: object):
    """Itera portas de entrada de forma compativel com NodeGraphQt."""
    if hasattr(node, "input_ports"):
        ports = node.input_ports()
        return ports.values() if isinstance(ports, dict) else ports
    if hasattr(node, "inputs"):
        ports = node.inputs()
        return ports.values() if isinstance(ports, dict) else ports
    return []


def iter_output_ports(node: object):
    """Itera portas de saida de forma compativel com NodeGraphQt."""
    if hasattr(node, "output_ports"):
        ports = node.output_ports()
        return ports.values() if isinstance(ports, dict) else ports
    if hasattr(node, "outputs"):
        ports = node.outputs()
        return ports.values() if isinstance(ports, dict) else ports
    return []


class NodeGraphPortService:
    """Objeto de servico para reutilizacao OO dos helpers de portas."""

    def port_connected(self, port: object) -> bool:
        return port_connected(port)

    def connected_ports(self, port: object):
        return connected_ports(port)

    def port_node(self, port: object):
        return port_node(port)

    def port_name(self, port: object) -> str:
        return port_name(port)

    def iter_input_ports(self, node: object):
        return iter_input_ports(node)

    def iter_output_ports(self, node: object):
        return iter_output_ports(node)
