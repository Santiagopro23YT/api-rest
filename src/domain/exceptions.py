"""Excepciones de dominio desacopladas de la capa HTTP y de persistencia."""


class DominioError(ValueError):
    """Error base para incumplimientos de reglas del dominio."""


class ValidacionError(DominioError):
    """Error de validación en datos de entrada o invariantes de entidad."""


class NoEncontradoError(DominioError):
    """Recurso o entidad no localizada en el almacenamiento."""


class ConflictoError(DominioError):
    """Conflicto por duplicidad o integridad referencial."""
