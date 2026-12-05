"""Entidad abstracta Persona con encapsulamiento y contrato polimórfico."""

from abc import ABC, abstractmethod

from .exceptions import ValidacionError


def validar_texto_obligatorio(valor: str, etiqueta: str) -> str:
    """Valida que una cadena no sea vacía y retorna su versión recortada."""
    if not isinstance(valor, str):
        raise ValidacionError(f"El campo {etiqueta} debe ser texto.")
    texto = valor.strip()
    if not texto:
        raise ValidacionError(f"El campo {etiqueta} es obligatorio.")
    return texto


class Persona(ABC):
    """Clase base abstracta para personas del sistema académico."""

    def __init__(
        self,
        nombre: str,
        documento: str,
        edad: int,
        id_persona: int | None = None,
    ):
        if isinstance(edad, bool) or not isinstance(edad, int) or edad <= 0:
            raise ValidacionError("La edad debe ser un entero mayor que cero.")
        self.__id_persona = id_persona
        self.__nombre = validar_texto_obligatorio(nombre, "nombre")
        self.__documento = validar_texto_obligatorio(documento, "documento")
        self.__edad = edad

    @property
    def id_persona(self) -> int | None:
        return self.__id_persona

    @property
    def nombre(self) -> str:
        return self.__nombre

    @property
    def documento(self) -> str:
        return self.__documento

    @property
    def edad(self) -> int:
        return self.__edad

    @abstractmethod
    def obtener_rol(self) -> str:
        """Retorna el rol académico de la persona."""

    @abstractmethod
    def mostrar_informacion(self) -> str:
        """Retorna la representación legible de la persona."""

    def _informacion_personal(self) -> str:
        return (
            f"{self.obtener_rol()} {self.__nombre} "
            f"- Documento: {self.__documento} - Edad: {self.__edad}"
        )
