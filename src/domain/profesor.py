"""Entidad Profesor que especializa a Persona."""

from .persona import Persona, validar_texto_obligatorio


class Profesor(Persona):
    """Docente responsable de uno o más cursos de formación."""

    def __init__(
        self,
        nombre: str,
        documento: str,
        edad: int,
        profesion: str,
        codigo: str,
        especialidad: str,
        id_profesor: int | None = None,
        id_persona: int | None = None,
    ):
        super().__init__(nombre=nombre, documento=documento, edad=edad, id_persona=id_persona)
        self.__id_profesor = id_profesor
        self.__profesion = validar_texto_obligatorio(profesion, "profesion")
        self.__codigo = validar_texto_obligatorio(codigo, "codigo")
        self.__especialidad = validar_texto_obligatorio(especialidad, "especialidad")

    @property
    def id_profesor(self) -> int | None:
        return self.__id_profesor

    @property
    def profesion(self) -> str:
        return self.__profesion

    @property
    def codigo(self) -> str:
        return self.__codigo

    @property
    def especialidad(self) -> str:
        return self.__especialidad

    def obtener_rol(self) -> str:
        return "Profesor"

    def mostrar_informacion(self) -> str:
        return (
            f"{self._informacion_personal()} - Profesión: {self.__profesion} "
            f"- Código: {self.__codigo} - Especialidad: {self.__especialidad}"
        )
