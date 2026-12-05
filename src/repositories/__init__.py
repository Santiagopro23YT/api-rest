"""Capa de repositorios e inversión de dependencias."""

from .db import ConexionPostgreSQL
from .interfaces import (
    RepositorioAprendices,
    RepositorioCalificaciones,
    RepositorioCursos,
    RepositorioEscritura,
    RepositorioInscripciones,
    RepositorioLectura,
    RepositorioModalidades,
    RepositorioProfesores,
)
from .memoria import (
    RepositorioMemoriaAprendices,
    RepositorioMemoriaCalificaciones,
    RepositorioMemoriaCursos,
    RepositorioMemoriaInscripciones,
    RepositorioMemoriaModalidades,
    RepositorioMemoriaProfesores,
)
from .postgres import (
    RepositorioAprendicesPostgres,
    RepositorioCalificacionesPostgres,
    RepositorioCursosPostgres,
    RepositorioInscripcionesPostgres,
    RepositorioModalidadesPostgres,
    RepositorioProfesoresPostgres,
)

__all__ = [
    "ConexionPostgreSQL",
    "RepositorioAprendices",
    "RepositorioAprendicesPostgres",
    "RepositorioCalificaciones",
    "RepositorioCalificacionesPostgres",
    "RepositorioCursos",
    "RepositorioCursosPostgres",
    "RepositorioEscritura",
    "RepositorioInscripciones",
    "RepositorioInscripcionesPostgres",
    "RepositorioLectura",
    "RepositorioMemoriaAprendices",
    "RepositorioMemoriaCalificaciones",
    "RepositorioMemoriaCursos",
    "RepositorioMemoriaInscripciones",
    "RepositorioMemoriaModalidades",
    "RepositorioMemoriaProfesores",
    "RepositorioModalidades",
    "RepositorioModalidadesPostgres",
    "RepositorioProfesores",
    "RepositorioProfesoresPostgres",
]
