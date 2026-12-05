"""Entidad Calificacion con validación decimal en el rango [0.00, 5.00]."""

from decimal import Decimal, InvalidOperation

from .exceptions import ValidacionError


class Calificacion:
    """Nota académica de una inscripción."""

    NOTA_MINIMA = Decimal("0.00")
    NOTA_MAXIMA = Decimal("5.00")

    def __init__(
        self,
        valor,
        numero: int = 1,
        id_calificacion: int | None = None,
        id_inscripcion: int | None = None,
    ):
        if isinstance(valor, bool):
            raise ValidacionError("La calificación debe ser un número válido.")
        try:
            nota = Decimal(str(valor))
        except InvalidOperation as exc:
            raise ValidacionError("La calificación debe ser un número válido.") from exc

        if not nota.is_finite() or nota < self.NOTA_MINIMA or nota > self.NOTA_MAXIMA:
            raise ValidacionError("La calificación debe estar entre 0.0 y 5.0.")

        if isinstance(numero, bool) or not isinstance(numero, int) or numero < 1:
            raise ValidacionError("El número de calificación debe ser un entero mayor o igual a 1.")

        self.__id_calificacion = id_calificacion
        self.__id_inscripcion = id_inscripcion
        self.__numero = numero
        self.__valor = nota.quantize(Decimal("0.01"))

    @property
    def id_calificacion(self) -> int | None:
        return self.__id_calificacion

    @property
    def id_inscripcion(self) -> int | None:
        return self.__id_inscripcion

    @property
    def numero(self) -> int:
        return self.__numero

    @property
    def valor(self) -> Decimal:
        return self.__valor
