"""Entidad Modalidad para clasificar los cursos de formación."""

from .persona import validar_texto_obligatorio


class Modalidad:
    """Modalidad de formación académica (titulada o complementaria)."""

    def __init__(self, nombre: str, id_modalidad: int | None = None):
        self.__id_modalidad = id_modalidad
        self.__nombre = validar_texto_obligatorio(nombre, "modalidad")

    @property
    def id_modalidad(self) -> int | None:
        return self.__id_modalidad

    @property
    def nombre(self) -> str:
        return self.__nombre
