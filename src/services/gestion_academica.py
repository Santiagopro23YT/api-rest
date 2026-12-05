"""Capa de servicios de aplicación desacoplada de la consola y del HTTP."""

from datetime import date

from src.domain import (
    Aprendiz,
    Calificacion,
    ConflictoError,
    Curso,
    Inscripcion,
    Modalidad,
    NoEncontradoError,
    Profesor,
)
from src.repositories import (
    RepositorioAprendices,
    RepositorioCalificaciones,
    RepositorioCursos,
    RepositorioInscripciones,
    RepositorioModalidades,
    RepositorioProfesores,
)


class GestionAcademica:
    """Coordina los casos de uso académicos usando repositorios inyectados (DIP)."""

    def __init__(
        self,
        profesores: RepositorioProfesores,
        aprendices: RepositorioAprendices,
        modalidades: RepositorioModalidades,
        cursos: RepositorioCursos,
        inscripciones: RepositorioInscripciones,
        calificaciones: RepositorioCalificaciones,
    ):
        self._profesores = profesores
        self._aprendices = aprendices
        self._modalidades = modalidades
        self._cursos = cursos
        self._inscripciones = inscripciones
        self._calificaciones = calificaciones

    # --- Profesores ---
    def registrar_profesor(
        self,
        nombre: str,
        documento: str,
        edad: int,
        profesion: str,
        codigo: str,
        especialidad: str,
    ) -> Profesor:
        profesor = Profesor(nombre, documento, edad, profesion, codigo, especialidad)
        return self._profesores.crear(profesor)

    def listar_profesores(
        self, documento: str | None = None, codigo: str | None = None
    ) -> list[Profesor]:
        if documento:
            prof = self._profesores.buscar_por_documento(documento)
            return [prof] if prof else []
        if codigo:
            prof = self._profesores.buscar_por_codigo(codigo)
            return [prof] if prof else []
        return self._profesores.listar()

    def buscar_profesor_por_id(self, id_profesor: int) -> Profesor:
        profesor = self._profesores.obtener_por_id(id_profesor)
        if not profesor:
            raise NoEncontradoError("No se encontró el profesor.")
        return profesor

    def buscar_profesor_por_documento(self, documento: str) -> Profesor:
        profesor = self._profesores.buscar_por_documento(documento)
        if not profesor:
            raise NoEncontradoError("No se encontró el profesor.")
        return profesor

    def actualizar_profesor(
        self,
        id_profesor: int,
        nombre: str,
        documento: str,
        edad: int,
        profesion: str,
        codigo: str,
        especialidad: str,
    ) -> Profesor:
        actual = self.buscar_profesor_por_id(id_profesor)
        actualizado = Profesor(
            nombre,
            documento,
            edad,
            profesion,
            codigo,
            especialidad,
            id_profesor=actual.id_profesor,
            id_persona=actual.id_persona,
        )
        return self._profesores.actualizar(actualizado)

    def eliminar_profesor(self, id_profesor: int) -> None:
        self.buscar_profesor_por_id(id_profesor)
        if self._cursos.listar_filtrados(id_profesor=id_profesor):
            raise ConflictoError("No se puede eliminar el profesor porque tiene cursos asignados.")
        self._profesores.eliminar(id_profesor)

    # --- Aprendices ---
    def registrar_aprendiz(
        self, nombre: str, documento: str, edad: int, contacto: str
    ) -> Aprendiz:
        aprendiz = Aprendiz(nombre, documento, edad, contacto)
        return self._aprendices.crear(aprendiz)

    def listar_aprendices(self, documento: str | None = None) -> list[Aprendiz]:
        if documento:
            aprendiz = self._aprendices.buscar_por_documento(documento)
            return [aprendiz] if aprendiz else []
        return self._aprendices.listar()

    def buscar_aprendiz_por_id(self, id_aprendiz: int) -> Aprendiz:
        aprendiz = self._aprendices.obtener_por_id(id_aprendiz)
        if not aprendiz:
            raise NoEncontradoError("No se encontró el aprendiz.")
        return aprendiz

    def buscar_aprendiz_por_documento(self, documento: str) -> Aprendiz:
        aprendiz = self._aprendices.buscar_por_documento(documento)
        if not aprendiz:
            raise NoEncontradoError("No se encontró el aprendiz.")
        return aprendiz

    def actualizar_aprendiz(
        self, id_aprendiz: int, nombre: str, documento: str, edad: int, contacto: str
    ) -> Aprendiz:
        actual = self.buscar_aprendiz_por_id(id_aprendiz)
        actualizado = Aprendiz(
            nombre,
            documento,
            edad,
            contacto,
            id_aprendiz=actual.id_aprendiz,
            id_persona=actual.id_persona,
        )
        return self._aprendices.actualizar(actualizado)

    def eliminar_aprendiz(self, id_aprendiz: int) -> None:
        self.buscar_aprendiz_por_id(id_aprendiz)
        if self._inscripciones.listar_filtradas(id_aprendiz=id_aprendiz):
            raise ConflictoError("No se puede eliminar el aprendiz porque tiene inscripciones registradas.")
        self._aprendices.eliminar(id_aprendiz)

    # --- Modalidades y Cursos ---
    def listar_modalidades(self) -> list[Modalidad]:
        return self._modalidades.listar()

    def _resolver_modalidad(self, id_modalidad: int | None = None, nombre: str | None = None) -> Modalidad:
        modalidad = None
        if id_modalidad is not None:
            modalidad = self._modalidades.obtener_por_id(id_modalidad)
        elif nombre:
            modalidad = self._modalidades.buscar_por_nombre(nombre)
        if not modalidad:
            raise NoEncontradoError("No se encontró la modalidad.")
        return modalidad

    def crear_curso(
        self,
        codigo: str,
        nombre: str,
        descripcion: str,
        duracion_horas: int,
        id_profesor: int,
        id_modalidad: int | None = None,
        modalidad_nombre: str | None = None,
    ) -> Curso:
        profesor = self.buscar_profesor_por_id(id_profesor)
        modalidad = self._resolver_modalidad(id_modalidad=id_modalidad, nombre=modalidad_nombre)
        curso = Curso(codigo, nombre, descripcion, duracion_horas, modalidad, profesor)
        return self._cursos.crear(curso)

    def listar_cursos(
        self,
        codigo: str | None = None,
        modalidad: str | None = None,
        id_profesor: int | None = None,
    ) -> list[Curso]:
        return self._cursos.listar_filtrados(
            codigo=codigo, modalidad=modalidad, id_profesor=id_profesor
        )

    def buscar_curso_por_id(self, id_curso: int) -> Curso:
        curso = self._cursos.obtener_por_id(id_curso)
        if not curso:
            raise NoEncontradoError("No se encontró el curso.")
        return curso

    def buscar_curso_por_codigo(self, codigo: str) -> Curso:
        curso = self._cursos.buscar_por_codigo(codigo)
        if not curso:
            raise NoEncontradoError("No se encontró el curso.")
        return curso

    def actualizar_curso(
        self,
        id_curso: int,
        codigo: str,
        nombre: str,
        descripcion: str,
        duracion_horas: int,
        id_profesor: int,
        id_modalidad: int | None = None,
        modalidad_nombre: str | None = None,
    ) -> Curso:
        self.buscar_curso_por_id(id_curso)
        profesor = self.buscar_profesor_por_id(id_profesor)
        modalidad = self._resolver_modalidad(id_modalidad=id_modalidad, nombre=modalidad_nombre)
        actualizado = Curso(
            codigo,
            nombre,
            descripcion,
            duracion_horas,
            modalidad,
            profesor,
            id_curso=id_curso,
        )
        return self._cursos.actualizar(actualizado)

    def eliminar_curso(self, id_curso: int) -> None:
        self.buscar_curso_por_id(id_curso)
        if self._inscripciones.listar_filtradas(id_curso=id_curso):
            raise ConflictoError("No se puede eliminar el curso porque tiene inscripciones registradas.")
        self._cursos.eliminar(id_curso)

    def cursos_por_profesor(self, id_profesor: int) -> list[Curso]:
        self.buscar_profesor_por_id(id_profesor)
        return self._cursos.listar_filtrados(id_profesor=id_profesor)

    # --- Inscripciones ---
    def inscribir_aprendiz(
        self,
        id_aprendiz: int,
        id_curso: int,
        estado: str = "Activa",
        fecha: date | None = None,
    ) -> Inscripcion:
        aprendiz = self.buscar_aprendiz_por_id(id_aprendiz)
        curso = self.buscar_curso_por_id(id_curso)
        if self._inscripciones.buscar_por_aprendiz_y_curso(id_aprendiz, id_curso):
            raise ConflictoError("El aprendiz ya está inscrito en este curso.")
        inscripcion = Inscripcion(aprendiz=aprendiz, curso=curso, fecha=fecha, estado=estado)
        return self._inscripciones.crear(inscripcion)

    def listar_inscripciones(
        self,
        id_aprendiz: int | None = None,
        id_curso: int | None = None,
        estado: str | None = None,
    ) -> list[Inscripcion]:
        return self._inscripciones.listar_filtradas(
            id_aprendiz=id_aprendiz, id_curso=id_curso, estado=estado
        )

    def buscar_inscripcion_por_id(self, id_inscripcion: int) -> Inscripcion:
        inscripcion = self._inscripciones.obtener_por_id(id_inscripcion)
        if not inscripcion:
            raise NoEncontradoError("No se encontró la inscripción.")
        return inscripcion

    def actualizar_estado_inscripcion(self, id_inscripcion: int, nuevo_estado: str) -> Inscripcion:
        inscripcion = self.buscar_inscripcion_por_id(id_inscripcion)
        inscripcion.cambiar_estado(nuevo_estado)
        return self._inscripciones.actualizar(inscripcion)

    def eliminar_inscripcion(self, id_inscripcion: int) -> None:
        self.buscar_inscripcion_por_id(id_inscripcion)
        self._inscripciones.eliminar(id_inscripcion)

    def cursos_por_aprendiz(self, id_aprendiz: int) -> list[Inscripcion]:
        self.buscar_aprendiz_por_id(id_aprendiz)
        return self._inscripciones.listar_filtradas(id_aprendiz=id_aprendiz)

    def aprendices_por_curso(self, id_curso: int) -> list[Inscripcion]:
        self.buscar_curso_por_id(id_curso)
        return self._inscripciones.listar_filtradas(id_curso=id_curso)

    # --- Calificaciones y Rendimiento ---
    def registrar_calificacion(self, id_inscripcion: int, valor) -> Calificacion:
        self.buscar_inscripcion_por_id(id_inscripcion)
        numero = self._calificaciones.siguiente_numero(id_inscripcion)
        calificacion = Calificacion(valor, numero=numero, id_inscripcion=id_inscripcion)
        return self._calificaciones.crear(calificacion)

    def listar_calificaciones(
        self, id_inscripcion: int | None = None, id_profesor: int | None = None
    ) -> list[Calificacion]:
        if id_inscripcion is not None:
            self.buscar_inscripcion_por_id(id_inscripcion)
            return self._calificaciones.listar_por_inscripcion(id_inscripcion)
        if id_profesor is not None:
            cursos = self.cursos_por_profesor(id_profesor)
            ids_cursos = {c.id_curso for c in cursos}
            inscripciones = [
                ins for ins in self._inscripciones.listar() if ins.curso.id_curso in ids_cursos
            ]
            notas = []
            for ins in inscripciones:
                notas.extend(ins.calificaciones)
            return notas
        return self._calificaciones.listar()

    def buscar_calificacion_por_id(self, id_calificacion: int) -> Calificacion:
        nota = self._calificaciones.obtener_por_id(id_calificacion)
        if not nota:
            raise NoEncontradoError("No se encontró la calificación.")
        return nota

    def modificar_calificacion(self, id_calificacion: int, nuevo_valor) -> Calificacion:
        actual = self.buscar_calificacion_por_id(id_calificacion)
        actualizada = Calificacion(
            nuevo_valor,
            numero=actual.numero,
            id_calificacion=actual.id_calificacion,
            id_inscripcion=actual.id_inscripcion,
        )
        return self._calificaciones.actualizar(actualizada)

    def eliminar_calificacion(self, id_calificacion: int) -> None:
        self.buscar_calificacion_por_id(id_calificacion)
        self._calificaciones.eliminar(id_calificacion)

    def resumen_inscripcion(self, inscripcion: Inscripcion) -> dict:
        promedio, resultado = inscripcion.evaluar()
        return {
            "id_inscripciones": inscripcion.id_inscripcion,
            "fecha": inscripcion.fecha.isoformat(),
            "estado": inscripcion.estado,
            "aprendiz": {
                "id_aprendices": inscripcion.aprendiz.id_aprendiz,
                "nombre": inscripcion.aprendiz.nombre,
                "documento": inscripcion.aprendiz.documento,
                "contacto": inscripcion.aprendiz.contacto,
            },
            "curso": {
                "id_cursos": inscripcion.curso.id_curso,
                "codigo": inscripcion.curso.codigo,
                "nombre": inscripcion.curso.nombre,
                "modalidad": inscripcion.curso.modalidad.nombre,
                "profesor_nombre": inscripcion.curso.profesor.nombre,
            },
            "calificaciones": [
                {
                    "id_calificaciones": nota.id_calificacion,
                    "numero": nota.numero,
                    "valor": str(nota.valor),
                }
                for nota in inscripcion.calificaciones
            ],
            "cantidad_calificaciones": len(inscripcion.calificaciones),
            "promedio": str(promedio) if promedio is not None else None,
            "resultado": resultado,
        }

    def rendimiento_por_inscripcion(self, id_inscripcion: int) -> dict:
        inscripcion = self.buscar_inscripcion_por_id(id_inscripcion)
        return self.resumen_inscripcion(inscripcion)

    def rendimiento_por_aprendiz(self, id_aprendiz: int) -> dict:
        aprendiz = self.buscar_aprendiz_por_id(id_aprendiz)
        inscripciones = self._inscripciones.listar_filtradas(id_aprendiz=id_aprendiz)
        registros = [self.resumen_inscripcion(ins) for ins in inscripciones]
        return {
            "aprendiz": {
                "id_aprendices": aprendiz.id_aprendiz,
                "nombre": aprendiz.nombre,
                "documento": aprendiz.documento,
                "edad": aprendiz.edad,
                "contacto": aprendiz.contacto,
            },
            "total_inscripciones": len(registros),
            "registros": registros,
        }

    def informe_por_curso(self, id_curso: int) -> dict:
        curso = self.buscar_curso_por_id(id_curso)
        inscripciones = self._inscripciones.listar_filtradas(id_curso=id_curso)
        estudiantes = [self.resumen_inscripcion(ins) for ins in inscripciones]
        return {
            "curso": {
                "id_cursos": curso.id_curso,
                "codigo": curso.codigo,
                "nombre": curso.nombre,
                "modalidad": curso.modalidad.nombre,
                "duracion_horas": curso.duracion_horas,
                "profesor_nombre": curso.profesor.nombre,
            },
            "total_inscritos": len(estudiantes),
            "resumen": {
                "aprobados": sum(1 for e in estudiantes if e["resultado"] == "Aprobado"),
                "reprobados": sum(1 for e in estudiantes if e["resultado"] == "Reprobado"),
                "pendientes": sum(1 for e in estudiantes if e["resultado"] == "Pendiente"),
            },
            "estudiantes": estudiantes,
        }
