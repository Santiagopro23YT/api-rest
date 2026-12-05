"""Entidad Aprendiz que especializa a Persona."""

from .persona import Persona, validar_texto_obligatorio


class Aprendiz(Persona):
    """Estudiante matriculado en cursos de formación."""

    def __init__(
        self,
        nombre: str,
        documento: str,
        edad: int,
        contacto: str,
        id_aprendiz: int | None = None,
        id_persona: int | None = None,
    ):
        super().__init__(nombre=nombre, documento=documento, edad=edad, id_persona=id_persona)
        self.__id_aprendiz = id_aprendiz
        self.__contacto = validar_texto_obligatorio(contacto, "contacto")

    @property
    def id_aprendiz(self) -> int | None:
        return self.__id_aprendiz

    @property
    def contacto(self) -> str:
        return self.__contacto

    def obtener_rol(self) -> str:
        return "Aprendiz"

    def mostrar_informacion(self) -> str:
        return f"{self._informacion_personal()} - Contacto: {self.__contacto}"
