"""Entidad Curso con asignación de modalidad y profesor responsable."""

from .exceptions import ValidacionError
from .modalidad import Modalidad
from .persona import validar_texto_obligatorio
from .profesor import Profesor


class Curso:
    """Curso de formación vinculado a una modalidad y un profesor responsable."""

    def __init__(
        self,
        codigo: str,
        nombre: str,
        descripcion: str,
        duracion_horas: int,
        modalidad: Modalidad,
        profesor: Profesor,
        id_curso: int | None = None,
    ):
        if isinstance(duracion_horas, bool) or not isinstance(duracion_horas, int) or duracion_horas <= 0:
            raise ValidacionError("La duración en horas debe ser un entero mayor que cero.")
        if not isinstance(modalidad, Modalidad):
            raise ValidacionError("La modalidad debe ser una instancia válida de Modalidad.")
        if not isinstance(profesor, Profesor):
            raise ValidacionError("El profesor responsable debe ser una instancia válida de Profesor.")

        self.__id_curso = id_curso
        self.__codigo = validar_texto_obligatorio(codigo, "codigo")
        self.__nombre = validar_texto_obligatorio(nombre, "nombre")
        self.__descripcion = validar_texto_obligatorio(descripcion, "descripcion")
        self.__duracion_horas = duracion_horas
        self.__modalidad = modalidad
        self.__profesor = profesor

    @property
    def id_curso(self) -> int | None:
        return self.__id_curso

    @property
    def codigo(self) -> str:
        return self.__codigo

    @property
    def nombre(self) -> str:
        return self.__nombre

    @property
    def descripcion(self) -> str:
        return self.__descripcion

    @property
    def duracion_horas(self) -> int:
        return self.__duracion_horas

    @property
    def modalidad(self) -> Modalidad:
        return self.__modalidad

    @property
    def profesor(self) -> Profesor:
        return self.__profesor
