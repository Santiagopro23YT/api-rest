"""Gestión de conexión a PostgreSQL 16 y traducción uniforme de errores SQL."""

from contextlib import contextmanager
import os
from pathlib import Path

from dotenv import load_dotenv
import psycopg
from psycopg import errors

from src.domain.exceptions import ConflictoError, ValidacionError

ROOT_DIR = Path(__file__).resolve().parent.parent.parent
load_dotenv(ROOT_DIR / ".env")


class ConexionPostgreSQL:
    """Proveedor de conexiones hacia PostgreSQL 16 configurado por entorno."""

    def __init__(
        self,
        host: str | None = None,
        port: int | None = None,
        dbname: str | None = None,
        user: str | None = None,
        password: str | None = None,
    ):
        self.host = host or os.getenv("DB_HOST", "127.0.0.1")
        self.port = port or int(os.getenv("DB_PORT", "5432"))
        self.dbname = dbname or os.getenv("DB_NAME", "gestion_academica")
        self.user = user or os.getenv("DB_USER", "postgres")
        self.password = password or os.getenv("DB_PASSWORD", "postgres")

    def conectar(self) -> psycopg.Connection:
        """Abre una nueva conexión PostgreSQL."""
        return psycopg.connect(
            host=self.host,
            port=self.port,
            dbname=self.dbname,
            user=self.user,
            password=self.password,
        )

    @contextmanager
    def transaccion(self):
        """Ejecuta operaciones dentro de una transacción con rollback automático ante fallos."""
        with self.conectar() as conn:
            try:
                yield conn
                conn.commit()
            except Exception as exc:
                conn.rollback()
                traducir_error_postgres(exc)
                raise


def traducir_error_postgres(exc: Exception) -> None:
    """Convierte errores de integridad PostgreSQL a excepciones de dominio."""
    if isinstance(exc, errors.UniqueViolation):
        raise ConflictoError("Ya existe un registro con ese identificador único.") from exc
    if isinstance(exc, errors.ForeignKeyViolation):
        raise ConflictoError(
            "No se puede completar la operación por referencias activas o inexistentes."
        ) from exc
    if isinstance(exc, errors.CheckViolation):
        raise ValidacionError("Los datos incumplen una restricción de dominio.") from exc
