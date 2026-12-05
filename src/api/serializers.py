"""Serialización JSON y validación de payloads de entrada para la API REST."""

from datetime import date

from src.domain import (
    Aprendiz,
    Calificacion,
    Curso,
    Inscripcion,
    Modalidad,
    Profesor,
    ValidacionError,
)


def requerir_entero(valor, etiqueta: str) -> int:
    """Valida que el valor recibido sea entero (excluyendo booleanos)."""
    if isinstance(valor, bool):
        raise ValidacionError(f"El campo {etiqueta} debe ser un número entero.")
    if isinstance(valor, int):
        return valor
    if isinstance(valor, str) and valor.strip().lstrip("-").isdigit():
        return int(valor.strip())
    raise ValidacionError(f"El campo {etiqueta} debe ser un número entero.")


def requerir_texto(payload: dict, campo: str) -> str:
    """Extrae un campo de texto obligatorio desde el diccionario JSON."""
    if campo not in payload or payload[campo] is None:
        raise ValidacionError(f"El campo {campo} es obligatorio.")
    valor = payload[campo]
    if not isinstance(valor, str) or not valor.strip():
        raise ValidacionError(f"El campo {campo} es obligatorio.")
    return valor.strip()


def parsear_fecha_opcional(valor) -> date | None:
    """Convierte una fecha ISO (YYYY-MM-DD) opcional a objeto date."""
    if valor is None:
        return None
    if not isinstance(valor, str):
        raise ValidacionError("El campo fecha debe tener formato YYYY-MM-DD.")
    try:
        return date.fromisoformat(valor.strip())
    except ValueError as exc:
        raise ValidacionError("El campo fecha debe tener formato YYYY-MM-DD.") from exc


def serializar_profesor(profesor: Profesor) -> dict:
    return {
        "id_profesores": profesor.id_profesor,
        "id_personas": profesor.id_persona,
        "nombre": profesor.nombre,
        "documento": profesor.documento,
        "edad": profesor.edad,
        "profesion": profesor.profesion,
        "codigo": profesor.codigo,
        "especialidad": profesor.especialidad,
    }


def serializar_aprendiz(aprendiz: Aprendiz) -> dict:
    return {
        "id_aprendices": aprendiz.id_aprendiz,
        "id_personas": aprendiz.id_persona,
        "nombre": aprendiz.nombre,
        "documento": aprendiz.documento,
        "edad": aprendiz.edad,
        "contacto": aprendiz.contacto,
    }


def serializar_modalidad(modalidad: Modalidad) -> dict:
    return {
        "id_modalidades": modalidad.id_modalidad,
        "nombre": modalidad.nombre,
    }


def serializar_curso(curso: Curso) -> dict:
    return {
        "id_cursos": curso.id_curso,
        "codigo": curso.codigo,
        "nombre": curso.nombre,
        "descripcion": curso.descripcion,
        "duracion_horas": curso.duracion_horas,
        "id_modalidades": curso.modalidad.id_modalidad,
        "modalidad": curso.modalidad.nombre,
        "id_profesores": curso.profesor.id_profesor,
        "profesor_nombre": curso.profesor.nombre,
    }


def serializar_calificacion(calificacion: Calificacion) -> dict:
    return {
        "id_calificaciones": calificacion.id_calificacion,
        "id_inscripciones": calificacion.id_inscripcion,
        "numero": calificacion.numero,
        "valor": str(calificacion.valor),
    }


def serializar_inscripcion(inscripcion: Inscripcion) -> dict:
    promedio, resultado = inscripcion.evaluar()
    return {
        "id_inscripciones": inscripcion.id_inscripcion,
        "id_aprendices": inscripcion.aprendiz.id_aprendiz,
        "aprendiz_nombre": inscripcion.aprendiz.nombre,
        "id_cursos": inscripcion.curso.id_curso,
        "curso_codigo": inscripcion.curso.codigo,
        "curso_nombre": inscripcion.curso.nombre,
        "fecha": inscripcion.fecha.isoformat(),
        "estado": inscripcion.estado,
        "promedio": str(promedio) if promedio is not None else None,
        "resultado": resultado,
    }
