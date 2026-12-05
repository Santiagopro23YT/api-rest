"""Entidades y excepciones del dominio académico."""

from .aprendiz import Aprendiz
from .calificacion import Calificacion
from .curso import Curso
from .exceptions import ConflictoError, DominioError, NoEncontradoError, ValidacionError
from .inscripcion import Inscripcion
from .modalidad import Modalidad
from .persona import Persona
from .profesor import Profesor

__all__ = [
    "Aprendiz",
    "Calificacion",
    "ConflictoError",
    "Curso",
    "DominioError",
    "Inscripcion",
    "Modalidad",
    "NoEncontradoError",
    "Persona",
    "Profesor",
    "ValidacionError",
]
