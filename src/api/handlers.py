"""Controladores HTTP que conectan las rutas REST con GestionAcademica."""

from src.domain import ValidacionError
from src.repositories import ConexionPostgreSQL
from src.services import GestionAcademica

from .router import Router
from .serializers import (
    parsear_fecha_opcional,
    requerir_entero,
    requerir_texto,
    serializar_aprendiz,
    serializar_calificacion,
    serializar_curso,
    serializar_inscripcion,
    serializar_modalidad,
    serializar_profesor,
)


def _primer_param(query: dict[str, list[str]], clave: str) -> str | None:
    valores = query.get(clave)
    if not valores:
        return None
    valor = valores[0].strip()
    return valor if valor else None


def _param_entero_opcional(query: dict[str, list[str]], clave: str) -> int | None:
    texto = _primer_param(query, clave)
    if texto is None:
        return None
    return requerir_entero(texto, clave)


def _id_ruta(params: dict[str, str], clave: str = "id") -> int:
    return requerir_entero(params[clave], clave)


def _extraer_ref_id(payload: dict, *claves: str) -> int:
    for clave in claves:
        if clave in payload and payload[clave] is not None:
            return requerir_entero(payload[clave], clave)
    raise ValidacionError(f"El campo {claves[0]} es obligatorio.")


class ControladorAcademico:
    """Agrupa los endpoints REST del sistema de gestión académica."""

    def __init__(self, sistema: GestionAcademica, conexion: ConexionPostgreSQL | None = None):
        self.sistema = sistema
        self.conexion = conexion

    def registrar_rutas(self, router: Router) -> None:
        router.registrar("GET", "/api/health", self.health)

        router.registrar("GET", "/api/profesores", self.listar_profesores)
        router.registrar("POST", "/api/profesores", self.crear_profesor)
        router.registrar("GET", "/api/profesores/{id}", self.obtener_profesor)
        router.registrar("PUT", "/api/profesores/{id}", self.actualizar_profesor)
        router.registrar("DELETE", "/api/profesores/{id}", self.eliminar_profesor)
        router.registrar("GET", "/api/profesores/{id}/cursos", self.cursos_por_profesor)

        router.registrar("GET", "/api/aprendices", self.listar_aprendices)
        router.registrar("POST", "/api/aprendices", self.crear_aprendiz)
        router.registrar("GET", "/api/aprendices/{id}", self.obtener_aprendiz)
        router.registrar("PUT", "/api/aprendices/{id}", self.actualizar_aprendiz)
        router.registrar("DELETE", "/api/aprendices/{id}", self.eliminar_aprendiz)
        router.registrar("GET", "/api/aprendices/{id}/cursos", self.cursos_por_aprendiz)
        router.registrar("GET", "/api/aprendices/{id}/rendimiento", self.rendimiento_por_aprendiz)

        router.registrar("GET", "/api/modalidades", self.listar_modalidades)

        router.registrar("GET", "/api/cursos", self.listar_cursos)
        router.registrar("POST", "/api/cursos", self.crear_curso)
        router.registrar("GET", "/api/cursos/{id}", self.obtener_curso)
        router.registrar("PUT", "/api/cursos/{id}", self.actualizar_curso)
        router.registrar("DELETE", "/api/cursos/{id}", self.eliminar_curso)
        router.registrar("GET", "/api/cursos/{id}/aprendices", self.aprendices_por_curso)
        router.registrar("GET", "/api/cursos/{id}/informe", self.informe_por_curso)

        router.registrar("GET", "/api/inscripciones", self.listar_inscripciones)
        router.registrar("POST", "/api/inscripciones", self.crear_inscripcion)
        router.registrar("GET", "/api/inscripciones/{id}", self.obtener_inscripcion)
        router.registrar("PATCH", "/api/inscripciones/{id}", self.actualizar_estado_inscripcion)
        router.registrar("DELETE", "/api/inscripciones/{id}", self.eliminar_inscripcion)
        router.registrar(
            "GET", "/api/inscripciones/{id}/calificaciones", self.calificaciones_por_inscripcion
        )

        router.registrar("GET", "/api/calificaciones", self.listar_calificaciones)
        router.registrar("POST", "/api/calificaciones", self.crear_calificacion)
        router.registrar("GET", "/api/calificaciones/{id}", self.obtener_calificacion)
        router.registrar("PUT", "/api/calificaciones/{id}", self.actualizar_calificacion)
        router.registrar("PATCH", "/api/calificaciones/{id}", self.actualizar_calificacion)
        router.registrar("DELETE", "/api/calificaciones/{id}", self.eliminar_calificacion)

    # --- Salud ---
    def health(self, params, query, body):
        motor = "memoria"
        if self.conexion is not None:
            with self.conexion.conectar() as conn, conn.cursor() as cur:
                cur.execute("SELECT 1")
                cur.fetchone()
            motor = "postgresql"
        return 200, {
            "status": "ok",
            "motor": motor,
            "mensaje": "API REST de Gestión Académica funcionando",
        }

    # --- Profesores ---
    def listar_profesores(self, params, query, body):
        profesores = self.sistema.listar_profesores(
            documento=_primer_param(query, "documento"),
            codigo=_primer_param(query, "codigo"),
        )
        return 200, [serializar_profesor(p) for p in profesores]

    def crear_profesor(self, params, query, body):
        profesor = self.sistema.registrar_profesor(
            nombre=requerir_texto(body, "nombre"),
            documento=requerir_texto(body, "documento"),
            edad=requerir_entero(body.get("edad"), "edad"),
            profesion=requerir_texto(body, "profesion"),
            codigo=requerir_texto(body, "codigo"),
            especialidad=requerir_texto(body, "especialidad"),
        )
        return 201, serializar_profesor(profesor)

    def obtener_profesor(self, params, query, body):
        profesor = self.sistema.buscar_profesor_por_id(_id_ruta(params))
        return 200, serializar_profesor(profesor)

    def actualizar_profesor(self, params, query, body):
        profesor = self.sistema.actualizar_profesor(
            id_profesor=_id_ruta(params),
            nombre=requerir_texto(body, "nombre"),
            documento=requerir_texto(body, "documento"),
            edad=requerir_entero(body.get("edad"), "edad"),
            profesion=requerir_texto(body, "profesion"),
            codigo=requerir_texto(body, "codigo"),
            especialidad=requerir_texto(body, "especialidad"),
        )
        return 200, serializar_profesor(profesor)

    def eliminar_profesor(self, params, query, body):
        self.sistema.eliminar_profesor(_id_ruta(params))
        return 204, None

    def cursos_por_profesor(self, params, query, body):
        id_profesor = _id_ruta(params)
        profesor = self.sistema.buscar_profesor_por_id(id_profesor)
        cursos = self.sistema.cursos_por_profesor(id_profesor)
        return 200, {
            "profesor": serializar_profesor(profesor),
            "cursos": [serializar_curso(c) for c in cursos],
        }

    # --- Aprendices ---
    def listar_aprendices(self, params, query, body):
        aprendices = self.sistema.listar_aprendices(documento=_primer_param(query, "documento"))
        return 200, [serializar_aprendiz(a) for a in aprendices]

    def crear_aprendiz(self, params, query, body):
        aprendiz = self.sistema.registrar_aprendiz(
            nombre=requerir_texto(body, "nombre"),
            documento=requerir_texto(body, "documento"),
            edad=requerir_entero(body.get("edad"), "edad"),
            contacto=requerir_texto(body, "contacto"),
        )
        return 201, serializar_aprendiz(aprendiz)

    def obtener_aprendiz(self, params, query, body):
        aprendiz = self.sistema.buscar_aprendiz_por_id(_id_ruta(params))
        return 200, serializar_aprendiz(aprendiz)

    def actualizar_aprendiz(self, params, query, body):
        aprendiz = self.sistema.actualizar_aprendiz(
            id_aprendiz=_id_ruta(params),
            nombre=requerir_texto(body, "nombre"),
            documento=requerir_texto(body, "documento"),
            edad=requerir_entero(body.get("edad"), "edad"),
            contacto=requerir_texto(body, "contacto"),
        )
        return 200, serializar_aprendiz(aprendiz)

    def eliminar_aprendiz(self, params, query, body):
        self.sistema.eliminar_aprendiz(_id_ruta(params))
        return 204, None

    def cursos_por_aprendiz(self, params, query, body):
        id_aprendiz = _id_ruta(params)
        aprendiz = self.sistema.buscar_aprendiz_por_id(id_aprendiz)
        inscripciones = self.sistema.cursos_por_aprendiz(id_aprendiz)
        return 200, {
            "aprendiz": serializar_aprendiz(aprendiz),
            "cursos": [
                {
                    "id_inscripciones": ins.id_inscripcion,
                    "fecha": ins.fecha.isoformat(),
                    "estado": ins.estado,
                    "curso": serializar_curso(ins.curso),
                }
                for ins in inscripciones
            ],
        }

    def rendimiento_por_aprendiz(self, params, query, body):
        return 200, self.sistema.rendimiento_por_aprendiz(_id_ruta(params))

    # --- Modalidades y Cursos ---
    def listar_modalidades(self, params, query, body):
        return 200, [serializar_modalidad(m) for m in self.sistema.listar_modalidades()]

    def _datos_curso(self, body: dict) -> dict:
        id_modalidad = (
            requerir_entero(body["id_modalidad"], "id_modalidad")
            if body.get("id_modalidad") is not None
            else None
        )
        modalidad_nombre = (
            requerir_texto(body, "modalidad") if id_modalidad is None else None
        )
        return {
            "codigo": requerir_texto(body, "codigo"),
            "nombre": requerir_texto(body, "nombre"),
            "descripcion": requerir_texto(body, "descripcion"),
            "duracion_horas": requerir_entero(body.get("duracion_horas"), "duracion_horas"),
            "id_profesor": _extraer_ref_id(body, "id_profesor", "id_profesores", "profesor"),
            "id_modalidad": id_modalidad,
            "modalidad_nombre": modalidad_nombre,
        }

    def listar_cursos(self, params, query, body):
        cursos = self.sistema.listar_cursos(
            codigo=_primer_param(query, "codigo"),
            modalidad=_primer_param(query, "modalidad"),
            id_profesor=_param_entero_opcional(query, "profesor"),
        )
        return 200, [serializar_curso(c) for c in cursos]

    def crear_curso(self, params, query, body):
        curso = self.sistema.crear_curso(**self._datos_curso(body))
        return 201, serializar_curso(curso)

    def obtener_curso(self, params, query, body):
        return 200, serializar_curso(self.sistema.buscar_curso_por_id(_id_ruta(params)))

    def actualizar_curso(self, params, query, body):
        curso = self.sistema.actualizar_curso(
            id_curso=_id_ruta(params),
            **self._datos_curso(body),
        )
        return 200, serializar_curso(curso)

    def eliminar_curso(self, params, query, body):
        self.sistema.eliminar_curso(_id_ruta(params))
        return 204, None

    def aprendices_por_curso(self, params, query, body):
        id_curso = _id_ruta(params)
        curso = self.sistema.buscar_curso_por_id(id_curso)
        inscripciones = self.sistema.aprendices_por_curso(id_curso)
        return 200, {
            "curso": serializar_curso(curso),
            "aprendices": [
                {
                    "id_inscripciones": ins.id_inscripcion,
                    "fecha": ins.fecha.isoformat(),
                    "estado": ins.estado,
                    "aprendiz": serializar_aprendiz(ins.aprendiz),
                }
                for ins in inscripciones
            ],
        }

    def informe_por_curso(self, params, query, body):
        return 200, self.sistema.informe_por_curso(_id_ruta(params))

    # --- Inscripciones ---
    def listar_inscripciones(self, params, query, body):
        inscripciones = self.sistema.listar_inscripciones(
            id_aprendiz=_param_entero_opcional(query, "aprendiz"),
            id_curso=_param_entero_opcional(query, "curso"),
            estado=_primer_param(query, "estado"),
        )
        return 200, [serializar_inscripcion(ins) for ins in inscripciones]

    def crear_inscripcion(self, params, query, body):
        estado = body.get("estado") if body.get("estado") is not None else "Activa"
        if not isinstance(estado, str):
            raise ValidacionError("El campo estado debe ser texto.")
        inscripcion = self.sistema.inscribir_aprendiz(
            id_aprendiz=_extraer_ref_id(body, "id_aprendiz", "id_aprendices", "aprendiz"),
            id_curso=_extraer_ref_id(body, "id_curso", "id_cursos", "curso"),
            estado=estado.strip(),
            fecha=parsear_fecha_opcional(body.get("fecha")),
        )
        return 201, serializar_inscripcion(inscripcion)

    def obtener_inscripcion(self, params, query, body):
        return 200, serializar_inscripcion(
            self.sistema.buscar_inscripcion_por_id(_id_ruta(params))
        )

    def actualizar_estado_inscripcion(self, params, query, body):
        inscripcion = self.sistema.actualizar_estado_inscripcion(
            id_inscripcion=_id_ruta(params),
            nuevo_estado=requerir_texto(body, "estado"),
        )
        return 200, serializar_inscripcion(inscripcion)

    def eliminar_inscripcion(self, params, query, body):
        self.sistema.eliminar_inscripcion(_id_ruta(params))
        return 204, None

    def calificaciones_por_inscripcion(self, params, query, body):
        return 200, self.sistema.rendimiento_por_inscripcion(_id_ruta(params))

    # --- Calificaciones ---
    def listar_calificaciones(self, params, query, body):
        notas = self.sistema.listar_calificaciones(
            id_inscripcion=_param_entero_opcional(query, "inscripcion"),
            id_profesor=_param_entero_opcional(query, "profesor"),
        )
        return 200, [serializar_calificacion(n) for n in notas]

    def crear_calificacion(self, params, query, body):
        if "valor" not in body or body["valor"] is None:
            raise ValidacionError("El campo valor es obligatorio.")
        nota = self.sistema.registrar_calificacion(
            id_inscripcion=_extraer_ref_id(
                body, "id_inscripcion", "id_inscripciones", "inscripcion"
            ),
            valor=body["valor"],
        )
        return 201, serializar_calificacion(nota)

    def obtener_calificacion(self, params, query, body):
        return 200, serializar_calificacion(
            self.sistema.buscar_calificacion_por_id(_id_ruta(params))
        )

    def actualizar_calificacion(self, params, query, body):
        if "valor" not in body or body["valor"] is None:
            raise ValidacionError("El campo valor es obligatorio.")
        nota = self.sistema.modificar_calificacion(
            id_calificacion=_id_ruta(params),
            nuevo_valor=body["valor"],
        )
        return 200, serializar_calificacion(nota)

    def eliminar_calificacion(self, params, query, body):
        self.sistema.eliminar_calificacion(_id_ruta(params))
        return 204, None
