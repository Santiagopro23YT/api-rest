"""Implementaciones en memoria de los repositorios para pruebas y LSP."""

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

from .interfaces import (
    RepositorioAprendices,
    RepositorioCalificaciones,
    RepositorioCursos,
    RepositorioInscripciones,
    RepositorioModalidades,
    RepositorioProfesores,
)


class RepositorioMemoriaProfesores(RepositorioProfesores):
    def __init__(self):
        self._datos: dict[int, Profesor] = {}
        self._seq = 1

    def obtener_por_id(self, id_entidad: int) -> Profesor | None:
        return self._datos.get(id_entidad)

    def listar(self) -> list[Profesor]:
        return list(self._datos.values())

    def buscar_por_documento(self, documento: str) -> Profesor | None:
        doc = documento.strip().lower()
        return next((p for p in self._datos.values() if p.documento.lower() == doc), None)

    def buscar_por_codigo(self, codigo: str) -> Profesor | None:
        cod = codigo.strip().lower()
        return next((p for p in self._datos.values() if p.codigo.lower() == cod), None)

    def crear(self, entidad: Profesor) -> Profesor:
        if self.buscar_por_documento(entidad.documento) or self.buscar_por_codigo(entidad.codigo):
            raise ConflictoError("Ya existe un profesor con ese documento o código.")
        nuevo_id = self._seq
        self._seq += 1
        creado = Profesor(
            entidad.nombre,
            entidad.documento,
            entidad.edad,
            entidad.profesion,
            entidad.codigo,
            entidad.especialidad,
            id_profesor=nuevo_id,
            id_persona=nuevo_id,
        )
        self._datos[nuevo_id] = creado
        return creado

    def actualizar(self, entidad: Profesor) -> Profesor:
        if entidad.id_profesor not in self._datos:
            raise NoEncontradoError("No se encontró el profesor.")
        for otro in self._datos.values():
            if otro.id_profesor != entidad.id_profesor and (
                otro.documento.lower() == entidad.documento.lower()
                or otro.codigo.lower() == entidad.codigo.lower()
            ):
                raise ConflictoError("Ya existe otro profesor con ese documento o código.")
        self._datos[entidad.id_profesor] = entidad
        return entidad

    def eliminar(self, id_entidad: int) -> bool:
        return self._datos.pop(id_entidad, None) is not None


class RepositorioMemoriaAprendices(RepositorioAprendices):
    def __init__(self):
        self._datos: dict[int, Aprendiz] = {}
        self._seq = 1

    def obtener_por_id(self, id_entidad: int) -> Aprendiz | None:
        return self._datos.get(id_entidad)

    def listar(self) -> list[Aprendiz]:
        return list(self._datos.values())

    def buscar_por_documento(self, documento: str) -> Aprendiz | None:
        doc = documento.strip().lower()
        return next((a for a in self._datos.values() if a.documento.lower() == doc), None)

    def crear(self, entidad: Aprendiz) -> Aprendiz:
        if self.buscar_por_documento(entidad.documento):
            raise ConflictoError("Ya existe un aprendiz con ese documento.")
        nuevo_id = self._seq
        self._seq += 1
        creado = Aprendiz(
            entidad.nombre,
            entidad.documento,
            entidad.edad,
            entidad.contacto,
            id_aprendiz=nuevo_id,
            id_persona=nuevo_id,
        )
        self._datos[nuevo_id] = creado
        return creado

    def actualizar(self, entidad: Aprendiz) -> Aprendiz:
        if entidad.id_aprendiz not in self._datos:
            raise NoEncontradoError("No se encontró el aprendiz.")
        for otro in self._datos.values():
            if otro.id_aprendiz != entidad.id_aprendiz and otro.documento.lower() == entidad.documento.lower():
                raise ConflictoError("Ya existe otro aprendiz con ese documento.")
        self._datos[entidad.id_aprendiz] = entidad
        return entidad

    def eliminar(self, id_entidad: int) -> bool:
        return self._datos.pop(id_entidad, None) is not None


class RepositorioMemoriaModalidades(RepositorioModalidades):
    def __init__(self):
        self._datos = {
            1: Modalidad("Formación titulada", id_modalidad=1),
            2: Modalidad("Formación complementaria", id_modalidad=2),
        }

    def obtener_por_id(self, id_entidad: int) -> Modalidad | None:
        return self._datos.get(id_entidad)

    def listar(self) -> list[Modalidad]:
        return list(self._datos.values())

    def buscar_por_nombre(self, nombre: str) -> Modalidad | None:
        clave = nombre.strip().lower()
        return next((m for m in self._datos.values() if m.nombre.lower() == clave), None)


class RepositorioMemoriaCursos(RepositorioCursos):
    def __init__(self):
        self._datos: dict[int, Curso] = {}
        self._seq = 1

    def obtener_por_id(self, id_entidad: int) -> Curso | None:
        return self._datos.get(id_entidad)

    def listar(self) -> list[Curso]:
        return list(self._datos.values())

    def buscar_por_codigo(self, codigo: str) -> Curso | None:
        cod = codigo.strip().lower()
        return next((c for c in self._datos.values() if c.codigo.lower() == cod), None)

    def listar_filtrados(
        self,
        codigo: str | None = None,
        modalidad: str | None = None,
        id_profesor: int | None = None,
    ) -> list[Curso]:
        resultado = self.listar()
        if codigo:
            resultado = [c for c in resultado if c.codigo.lower() == codigo.strip().lower()]
        if modalidad:
            resultado = [c for c in resultado if c.modalidad.nombre.lower() == modalidad.strip().lower()]
        if id_profesor is not None:
            resultado = [c for c in resultado if c.profesor.id_profesor == id_profesor]
        return resultado

    def crear(self, entidad: Curso) -> Curso:
        if self.buscar_por_codigo(entidad.codigo):
            raise ConflictoError("Ya existe un curso con ese código.")
        nuevo_id = self._seq
        self._seq += 1
        creado = Curso(
            entidad.codigo,
            entidad.nombre,
            entidad.descripcion,
            entidad.duracion_horas,
            entidad.modalidad,
            entidad.profesor,
            id_curso=nuevo_id,
        )
        self._datos[nuevo_id] = creado
        return creado

    def actualizar(self, entidad: Curso) -> Curso:
        if entidad.id_curso not in self._datos:
            raise NoEncontradoError("No se encontró el curso.")
        for otro in self._datos.values():
            if otro.id_curso != entidad.id_curso and otro.codigo.lower() == entidad.codigo.lower():
                raise ConflictoError("Ya existe otro curso con ese código.")
        self._datos[entidad.id_curso] = entidad
        return entidad

    def eliminar(self, id_entidad: int) -> bool:
        return self._datos.pop(id_entidad, None) is not None


class RepositorioMemoriaInscripciones(RepositorioInscripciones):
    def __init__(self, calificaciones_repo: "RepositorioMemoriaCalificaciones"):
        self._datos: dict[int, Inscripcion] = {}
        self._calificaciones_repo = calificaciones_repo
        self._seq = 1

    def _hidratar(self, ins: Inscripcion) -> Inscripcion:
        notas = self._calificaciones_repo.listar_por_inscripcion(ins.id_inscripcion)
        return Inscripcion(
            ins.aprendiz,
            ins.curso,
            fecha=ins.fecha,
            estado=ins.estado,
            id_inscripcion=ins.id_inscripcion,
            calificaciones=notas,
        )

    def obtener_por_id(self, id_entidad: int) -> Inscripcion | None:
        ins = self._datos.get(id_entidad)
        return self._hidratar(ins) if ins else None

    def listar(self) -> list[Inscripcion]:
        return [self._hidratar(ins) for ins in self._datos.values()]

    def buscar_por_aprendiz_y_curso(self, id_aprendiz: int, id_curso: int) -> Inscripcion | None:
        for ins in self._datos.values():
            if ins.aprendiz.id_aprendiz == id_aprendiz and ins.curso.id_curso == id_curso:
                return self._hidratar(ins)
        return None

    def listar_filtradas(
        self,
        id_aprendiz: int | None = None,
        id_curso: int | None = None,
        estado: str | None = None,
    ) -> list[Inscripcion]:
        resultado = self.listar()
        if id_aprendiz is not None:
            resultado = [i for i in resultado if i.aprendiz.id_aprendiz == id_aprendiz]
        if id_curso is not None:
            resultado = [i for i in resultado if i.curso.id_curso == id_curso]
        if estado:
            resultado = [i for i in resultado if i.estado.lower() == estado.strip().lower()]
        return resultado

    def crear(self, entidad: Inscripcion) -> Inscripcion:
        if self.buscar_por_aprendiz_y_curso(entidad.aprendiz.id_aprendiz, entidad.curso.id_curso):
            raise ConflictoError("El aprendiz ya está inscrito en este curso.")
        nuevo_id = self._seq
        self._seq += 1
        creada = Inscripcion(
            entidad.aprendiz,
            entidad.curso,
            fecha=entidad.fecha,
            estado=entidad.estado,
            id_inscripcion=nuevo_id,
        )
        self._datos[nuevo_id] = creada
        return creada

    def actualizar(self, entidad: Inscripcion) -> Inscripcion:
        if entidad.id_inscripcion not in self._datos:
            raise NoEncontradoError("No se encontró la inscripción.")
        self._datos[entidad.id_inscripcion] = entidad
        return self._hidratar(entidad)

    def eliminar(self, id_entidad: int) -> bool:
        eliminado = self._datos.pop(id_entidad, None) is not None
        if eliminado:
            self._calificaciones_repo.eliminar_por_inscripcion(id_entidad)
        return eliminado


class RepositorioMemoriaCalificaciones(RepositorioCalificaciones):
    def __init__(self):
        self._datos: dict[int, Calificacion] = {}
        self._seq = 1

    def obtener_por_id(self, id_entidad: int) -> Calificacion | None:
        return self._datos.get(id_entidad)

    def listar(self) -> list[Calificacion]:
        return sorted(self._datos.values(), key=lambda c: c.id_calificacion or 0)

    def listar_por_inscripcion(self, id_inscripcion: int) -> list[Calificacion]:
        notas = [c for c in self._datos.values() if c.id_inscripcion == id_inscripcion]
        return sorted(notas, key=lambda c: c.numero)

    def siguiente_numero(self, id_inscripcion: int) -> int:
        notas = self.listar_por_inscripcion(id_inscripcion)
        return (max((n.numero for n in notas), default=0)) + 1

    def crear(self, entidad: Calificacion) -> Calificacion:
        nuevo_id = self._seq
        self._seq += 1
        creada = Calificacion(
            entidad.valor,
            numero=entidad.numero,
            id_calificacion=nuevo_id,
            id_inscripcion=entidad.id_inscripcion,
        )
        self._datos[nuevo_id] = creada
        return creada

    def actualizar(self, entidad: Calificacion) -> Calificacion:
        if entidad.id_calificacion not in self._datos:
            raise NoEncontradoError("No se encontró la calificación.")
        self._datos[entidad.id_calificacion] = entidad
        return entidad

    def eliminar(self, id_entidad: int) -> bool:
        return self._datos.pop(id_entidad, None) is not None

    def eliminar_por_inscripcion(self, id_inscripcion: int) -> None:
        ids = [cid for cid, c in self._datos.items() if c.id_inscripcion == id_inscripcion]
        for cid in ids:
            del self._datos[cid]
