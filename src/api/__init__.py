"""Capa HTTP REST manual del sistema de gestión académica."""

from .server import construir_sistema_postgres, crear_servidor

__all__ = ["construir_sistema_postgres", "crear_servidor"]
