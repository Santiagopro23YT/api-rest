"""Contratos abstractos de repositorio aplicando ISP y DIP (SOLID)."""

from abc import ABC, abstractmethod
from typing import Generic, TypeVar

from src.domain import (
    Aprendiz,
    Calificacion,
    Curso,
    Inscripcion,
    Modalidad,
    Profesor,
)

T = TypeVar("T")


class RepositorioLectura(ABC, Generic[T]):
    """Contrato segregado para operaciones de lectura."""

    @abstractmethod
    def obtener_por_id(self, id_entidad: int) -> T | None:
        """Retorna la entidad por su identificador o None."""

    @abstractmethod
    def listar(self) -> list[T]:
        """Lista todas las entidades registradas."""


class RepositorioEscritura(ABC, Generic[T]):
    """Contrato segregado para operaciones de escritura."""

    @abstractmethod
    def crear(self, entidad: T) -> T:
        """Persiste una nueva entidad y retorna su instancia con ID."""

    @abstractmethod
    def actualizar(self, entidad: T) -> T:
        """Actualiza una entidad existente."""

    @abstractmethod
    def eliminar(self, id_entidad: int) -> bool:
        """Elimina una entidad por ID; retorna False si no existía."""


class RepositorioProfesores(RepositorioLectura[Profesor], RepositorioEscritura[Profesor], ABC):
    @abstractmethod
    def buscar_por_documento(self, documento: str) -> Profesor | None:
        """Busca un profesor por su documento de identidad."""

    @abstractmethod
    def buscar_por_codigo(self, codigo: str) -> Profesor | None:
        """Busca un profesor por su código institucional."""


class RepositorioAprendices(RepositorioLectura[Aprendiz], RepositorioEscritura[Aprendiz], ABC):
    @abstractmethod
    def buscar_por_documento(self, documento: str) -> Aprendiz | None:
        """Busca un aprendiz por su documento de identidad."""


class RepositorioModalidades(RepositorioLectura[Modalidad], ABC):
    @abstractmethod
    def buscar_por_nombre(self, nombre: str) -> Modalidad | None:
        """Busca una modalidad por su nombre exacto."""


class RepositorioCursos(RepositorioLectura[Curso], RepositorioEscritura[Curso], ABC):
    @abstractmethod
    def buscar_por_codigo(self, codigo: str) -> Curso | None:
        """Busca un curso por su código único."""

    @abstractmethod
    def listar_filtrados(
        self,
        codigo: str | None = None,
        modalidad: str | None = None,
        id_profesor: int | None = None,
    ) -> list[Curso]:
        """Lista cursos aplicando filtros opcionales."""


class RepositorioInscripciones(
    RepositorioLectura[Inscripcion], RepositorioEscritura[Inscripcion], ABC
):
    @abstractmethod
    def buscar_por_aprendiz_y_curso(self, id_aprendiz: int, id_curso: int) -> Inscripcion | None:
        """Busca una inscripción única por aprendiz y curso."""

    @abstractmethod
    def listar_filtradas(
        self,
        id_aprendiz: int | None = None,
        id_curso: int | None = None,
        estado: str | None = None,
    ) -> list[Inscripcion]:
        """Lista inscripciones aplicando filtros opcionales."""


class RepositorioCalificaciones(
    RepositorioLectura[Calificacion], RepositorioEscritura[Calificacion], ABC
):
    @abstractmethod
    def listar_por_inscripcion(self, id_inscripcion: int) -> list[Calificacion]:
        """Lista las calificaciones ordenadas de una inscripción."""

    @abstractmethod
    def siguiente_numero(self, id_inscripcion: int) -> int:
        """Obtiene el próximo número secuencial de nota para una inscripción."""
