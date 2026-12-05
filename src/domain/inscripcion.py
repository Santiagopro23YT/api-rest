"""Entidad Inscripcion que resuelve la relación N:M y evalúa el rendimiento."""

from datetime import date
from decimal import Decimal

from .aprendiz import Aprendiz
from .calificacion import Calificacion
from .curso import Curso
from .exceptions import ValidacionError


class Inscripcion:
    """Inscripción de un aprendiz en un curso con sus calificaciones y estado."""

    MINIMO_CALIFICACIONES = 3
    NOTA_APROBACION = Decimal("3.00")
    ESTADOS_VALIDOS = ("Activa", "Retirada", "Finalizada")

    def __init__(
        self,
        aprendiz: Aprendiz,
        curso: Curso,
        fecha: date | None = None,
        estado: str = "Activa",
        id_inscripcion: int | None = None,
        calificaciones: list[Calificacion] | tuple[Calificacion, ...] = (),
    ):
        if not isinstance(aprendiz, Aprendiz):
            raise ValidacionError("El aprendiz debe ser una instancia válida de Aprendiz.")
        if not isinstance(curso, Curso):
            raise ValidacionError("El curso debe ser una instancia válida de Curso.")
        if estado not in self.ESTADOS_VALIDOS:
            raise ValidacionError("El estado de inscripción no es válido.")

        self.__id_inscripcion = id_inscripcion
        self.__aprendiz = aprendiz
        self.__curso = curso
        self.__fecha = fecha or date.today()
        self.__estado = estado
        self.__calificaciones: list[Calificacion] = list(calificaciones)

    @property
    def id_inscripcion(self) -> int | None:
        return self.__id_inscripcion

    @property
    def aprendiz(self) -> Aprendiz:
        return self.__aprendiz

    @property
    def curso(self) -> Curso:
        return self.__curso

    @property
    def fecha(self) -> date:
        return self.__fecha

    @property
    def estado(self) -> str:
        return self.__estado

    @property
    def calificaciones(self) -> tuple[Calificacion, ...]:
        return tuple(self.__calificaciones)

    def cambiar_estado(self, nuevo_estado: str) -> None:
        """Actualiza el estado de la inscripción validando los valores permitidos."""
        if nuevo_estado not in self.ESTADOS_VALIDOS:
            raise ValidacionError("El estado de inscripción no es válido.")
        self.__estado = nuevo_estado

    def registrar_calificacion(self, calificacion: Calificacion) -> None:
        """Agrega una calificación a la inscripción."""
        if not isinstance(calificacion, Calificacion):
            raise ValidacionError("La calificación debe ser una instancia válida de Calificacion.")
        self.__calificaciones.append(calificacion)

    def modificar_calificacion(self, numero_calificacion: int, calificacion: Calificacion) -> None:
        """Reemplaza una calificación existente identificada por su número."""
        for idx, actual in enumerate(self.__calificaciones):
            if actual.numero == numero_calificacion:
                self.__calificaciones[idx] = calificacion
                return
        raise ValidacionError("El número de calificación no existe.")

    def promedio(self) -> Decimal | None:
        """Calcula el promedio cuando existen al menos 3 calificaciones."""
        cantidad = len(self.__calificaciones)
        if cantidad < self.MINIMO_CALIFICACIONES:
            return None
        suma = sum((nota.valor for nota in self.__calificaciones), start=Decimal("0.00"))
        return (suma / Decimal(cantidad)).quantize(Decimal("0.01"))

    def evaluar(self) -> tuple[Decimal | None, str]:
        """Retorna el promedio y el resultado académico (Pendiente, Aprobado o Reprobado)."""
        promedio = self.promedio()
        if promedio is None:
            return None, "Pendiente"
        resultado = "Aprobado" if promedio >= self.NOTA_APROBACION else "Reprobado"
        return promedio, resultado

    def resultado(self) -> str:
        """Retorna únicamente el texto del resultado académico."""
        _, estado_resultado = self.evaluar()
        return estado_resultado
