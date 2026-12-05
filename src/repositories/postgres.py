"""Implementaciones PostgreSQL (psycopg) de los repositorios de dominio."""

from src.domain import (
    Aprendiz,
    Calificacion,
    Curso,
    Inscripcion,
    Modalidad,
    NoEncontradoError,
    Profesor,
)

from .db import ConexionPostgreSQL
from .interfaces import (
    RepositorioAprendices,
    RepositorioCalificaciones,
    RepositorioCursos,
    RepositorioInscripciones,
    RepositorioModalidades,
    RepositorioProfesores,
)


def _mapear_profesor(row: tuple) -> Profesor:
    return Profesor(
        id_profesor=row[0],
        id_persona=row[1],
        nombre=row[2],
        documento=row[3],
        edad=row[4],
        profesion=row[5],
        codigo=row[6],
        especialidad=row[7],
    )


def _mapear_aprendiz(row: tuple) -> Aprendiz:
    return Aprendiz(
        id_aprendiz=row[0],
        id_persona=row[1],
        nombre=row[2],
        documento=row[3],
        edad=row[4],
        contacto=row[5],
    )


def _mapear_curso(row: tuple) -> Curso:
    profesor = _mapear_profesor(row[7:15])
    modalidad = Modalidad(id_modalidad=row[5], nombre=row[6])
    return Curso(
        id_curso=row[0],
        codigo=row[1],
        nombre=row[2],
        descripcion=row[3],
        duracion_horas=row[4],
        modalidad=modalidad,
        profesor=profesor,
    )


def _mapear_calificacion(row: tuple) -> Calificacion:
    return Calificacion(
        id_calificacion=row[0],
        id_inscripcion=row[1],
        numero=row[2],
        valor=row[3],
    )


class RepositorioProfesoresPostgres(RepositorioProfesores):
    _SELECT_BASE = """
        SELECT pr.id_profesores, pe.id_personas, pe.nombre, pe.documento, pe.edad,
               pr.profesion, pr.codigo, pr.especialidad
        FROM profesores pr
        JOIN personas pe ON pe.id_personas = pr.id_personas
    """

    def __init__(self, conexion: ConexionPostgreSQL):
        self.conexion = conexion

    def obtener_por_id(self, id_entidad: int) -> Profesor | None:
        with self.conexion.transaccion() as conn, conn.cursor() as cur:
            cur.execute(f"{self._SELECT_BASE} WHERE pr.id_profesores = %s", (id_entidad,))
            row = cur.fetchone()
            return _mapear_profesor(row) if row else None

    def listar(self) -> list[Profesor]:
        with self.conexion.transaccion() as conn, conn.cursor() as cur:
            cur.execute(f"{self._SELECT_BASE} ORDER BY pe.nombre, pr.id_profesores")
            return [_mapear_profesor(row) for row in cur.fetchall()]

    def buscar_por_documento(self, documento: str) -> Profesor | None:
        with self.conexion.transaccion() as conn, conn.cursor() as cur:
            cur.execute(
                f"{self._SELECT_BASE} WHERE LOWER(pe.documento) = LOWER(%s)",
                (documento.strip(),),
            )
            row = cur.fetchone()
            return _mapear_profesor(row) if row else None

    def buscar_por_codigo(self, codigo: str) -> Profesor | None:
        with self.conexion.transaccion() as conn, conn.cursor() as cur:
            cur.execute(
                f"{self._SELECT_BASE} WHERE LOWER(pr.codigo) = LOWER(%s)",
                (codigo.strip(),),
            )
            row = cur.fetchone()
            return _mapear_profesor(row) if row else None

    def crear(self, entidad: Profesor) -> Profesor:
        with self.conexion.transaccion() as conn, conn.cursor() as cur:
            cur.execute(
                """
                INSERT INTO personas (nombre, documento, edad)
                VALUES (%s, %s, %s)
                RETURNING id_personas
                """,
                (entidad.nombre, entidad.documento, entidad.edad),
            )
            id_persona = cur.fetchone()[0]
            cur.execute(
                """
                INSERT INTO profesores (id_personas, profesion, codigo, especialidad)
                VALUES (%s, %s, %s, %s)
                RETURNING id_profesores
                """,
                (id_persona, entidad.profesion, entidad.codigo, entidad.especialidad),
            )
            id_profesor = cur.fetchone()[0]
            return Profesor(
                entidad.nombre,
                entidad.documento,
                entidad.edad,
                entidad.profesion,
                entidad.codigo,
                entidad.especialidad,
                id_profesor=id_profesor,
                id_persona=id_persona,
            )

    def actualizar(self, entidad: Profesor) -> Profesor:
        with self.conexion.transaccion() as conn, conn.cursor() as cur:
            cur.execute(
                """
                UPDATE profesores
                SET profesion = %s, codigo = %s, especialidad = %s
                WHERE id_profesores = %s
                RETURNING id_personas
                """,
                (entidad.profesion, entidad.codigo, entidad.especialidad, entidad.id_profesor),
            )
            row = cur.fetchone()
            if not row:
                raise NoEncontradoError("No se encontró el profesor.")
            id_persona = row[0]
            cur.execute(
                """
                UPDATE personas
                SET nombre = %s, documento = %s, edad = %s
                WHERE id_personas = %s
                """,
                (entidad.nombre, entidad.documento, entidad.edad, id_persona),
            )
            return Profesor(
                entidad.nombre,
                entidad.documento,
                entidad.edad,
                entidad.profesion,
                entidad.codigo,
                entidad.especialidad,
                id_profesor=entidad.id_profesor,
                id_persona=id_persona,
            )

    def eliminar(self, id_entidad: int) -> bool:
        with self.conexion.transaccion() as conn, conn.cursor() as cur:
            cur.execute(
                "SELECT id_personas FROM profesores WHERE id_profesores = %s",
                (id_entidad,),
            )
            row = cur.fetchone()
            if not row:
                return False
            id_persona = row[0]
            cur.execute("DELETE FROM profesores WHERE id_profesores = %s", (id_entidad,))
            cur.execute(
                """
                DELETE FROM personas p
                WHERE p.id_personas = %s
                  AND NOT EXISTS (SELECT 1 FROM aprendices a WHERE a.id_personas = p.id_personas)
                """,
                (id_persona,),
            )
            return True


class RepositorioAprendicesPostgres(RepositorioAprendices):
    _SELECT_BASE = """
        SELECT a.id_aprendices, pe.id_personas, pe.nombre, pe.documento, pe.edad, a.contacto
        FROM aprendices a
        JOIN personas pe ON pe.id_personas = a.id_personas
    """

    def __init__(self, conexion: ConexionPostgreSQL):
        self.conexion = conexion

    def obtener_por_id(self, id_entidad: int) -> Aprendiz | None:
        with self.conexion.transaccion() as conn, conn.cursor() as cur:
            cur.execute(f"{self._SELECT_BASE} WHERE a.id_aprendices = %s", (id_entidad,))
            row = cur.fetchone()
            return _mapear_aprendiz(row) if row else None

    def listar(self) -> list[Aprendiz]:
        with self.conexion.transaccion() as conn, conn.cursor() as cur:
            cur.execute(f"{self._SELECT_BASE} ORDER BY pe.nombre, a.id_aprendices")
            return [_mapear_aprendiz(row) for row in cur.fetchall()]

    def buscar_por_documento(self, documento: str) -> Aprendiz | None:
        with self.conexion.transaccion() as conn, conn.cursor() as cur:
            cur.execute(
                f"{self._SELECT_BASE} WHERE LOWER(pe.documento) = LOWER(%s)",
                (documento.strip(),),
            )
            row = cur.fetchone()
            return _mapear_aprendiz(row) if row else None

    def crear(self, entidad: Aprendiz) -> Aprendiz:
        with self.conexion.transaccion() as conn, conn.cursor() as cur:
            cur.execute(
                """
                INSERT INTO personas (nombre, documento, edad)
                VALUES (%s, %s, %s)
                RETURNING id_personas
                """,
                (entidad.nombre, entidad.documento, entidad.edad),
            )
            id_persona = cur.fetchone()[0]
            cur.execute(
                """
                INSERT INTO aprendices (id_personas, contacto)
                VALUES (%s, %s)
                RETURNING id_aprendices
                """,
                (id_persona, entidad.contacto),
            )
            id_aprendiz = cur.fetchone()[0]
            return Aprendiz(
                entidad.nombre,
                entidad.documento,
                entidad.edad,
                entidad.contacto,
                id_aprendiz=id_aprendiz,
                id_persona=id_persona,
            )

    def actualizar(self, entidad: Aprendiz) -> Aprendiz:
        with self.conexion.transaccion() as conn, conn.cursor() as cur:
            cur.execute(
                """
                UPDATE aprendices
                SET contacto = %s
                WHERE id_aprendices = %s
                RETURNING id_personas
                """,
                (entidad.contacto, entidad.id_aprendiz),
            )
            row = cur.fetchone()
            if not row:
                raise NoEncontradoError("No se encontró el aprendiz.")
            id_persona = row[0]
            cur.execute(
                """
                UPDATE personas
                SET nombre = %s, documento = %s, edad = %s
                WHERE id_personas = %s
                """,
                (entidad.nombre, entidad.documento, entidad.edad, id_persona),
            )
            return Aprendiz(
                entidad.nombre,
                entidad.documento,
                entidad.edad,
                entidad.contacto,
                id_aprendiz=entidad.id_aprendiz,
                id_persona=id_persona,
            )

    def eliminar(self, id_entidad: int) -> bool:
        with self.conexion.transaccion() as conn, conn.cursor() as cur:
            cur.execute(
                "SELECT id_personas FROM aprendices WHERE id_aprendices = %s",
                (id_entidad,),
            )
            row = cur.fetchone()
            if not row:
                return False
            id_persona = row[0]
            cur.execute("DELETE FROM aprendices WHERE id_aprendices = %s", (id_entidad,))
            cur.execute(
                """
                DELETE FROM personas p
                WHERE p.id_personas = %s
                  AND NOT EXISTS (SELECT 1 FROM profesores pr WHERE pr.id_personas = p.id_personas)
                """,
                (id_persona,),
            )
            return True


class RepositorioModalidadesPostgres(RepositorioModalidades):
    def __init__(self, conexion: ConexionPostgreSQL):
        self.conexion = conexion

    def obtener_por_id(self, id_entidad: int) -> Modalidad | None:
        with self.conexion.transaccion() as conn, conn.cursor() as cur:
            cur.execute(
                "SELECT id_modalidades, nombre FROM modalidades WHERE id_modalidades = %s",
                (id_entidad,),
            )
            row = cur.fetchone()
            return Modalidad(id_modalidad=row[0], nombre=row[1]) if row else None

    def listar(self) -> list[Modalidad]:
        with self.conexion.transaccion() as conn, conn.cursor() as cur:
            cur.execute("SELECT id_modalidades, nombre FROM modalidades ORDER BY id_modalidades")
            return [Modalidad(id_modalidad=row[0], nombre=row[1]) for row in cur.fetchall()]

    def buscar_por_nombre(self, nombre: str) -> Modalidad | None:
        with self.conexion.transaccion() as conn, conn.cursor() as cur:
            cur.execute(
                "SELECT id_modalidades, nombre FROM modalidades WHERE LOWER(nombre) = LOWER(%s)",
                (nombre.strip(),),
            )
            row = cur.fetchone()
            return Modalidad(id_modalidad=row[0], nombre=row[1]) if row else None


class RepositorioCursosPostgres(RepositorioCursos):
    _SELECT_BASE = """
        SELECT c.id_cursos, c.codigo, c.nombre, c.descripcion, c.duracion_horas,
               m.id_modalidades, m.nombre,
               pr.id_profesores, pe.id_personas, pe.nombre, pe.documento, pe.edad,
               pr.profesion, pr.codigo, pr.especialidad
        FROM cursos c
        JOIN modalidades m ON m.id_modalidades = c.id_modalidades
        JOIN profesores pr ON pr.id_profesores = c.id_profesores
        JOIN personas pe ON pe.id_personas = pr.id_personas
    """

    def __init__(self, conexion: ConexionPostgreSQL):
        self.conexion = conexion

    def obtener_por_id(self, id_entidad: int) -> Curso | None:
        with self.conexion.transaccion() as conn, conn.cursor() as cur:
            cur.execute(f"{self._SELECT_BASE} WHERE c.id_cursos = %s", (id_entidad,))
            row = cur.fetchone()
            return _mapear_curso(row) if row else None

    def listar(self) -> list[Curso]:
        return self.listar_filtrados()

    def buscar_por_codigo(self, codigo: str) -> Curso | None:
        with self.conexion.transaccion() as conn, conn.cursor() as cur:
            cur.execute(
                f"{self._SELECT_BASE} WHERE LOWER(c.codigo) = LOWER(%s)",
                (codigo.strip(),),
            )
            row = cur.fetchone()
            return _mapear_curso(row) if row else None

    def listar_filtrados(
        self,
        codigo: str | None = None,
        modalidad: str | None = None,
        id_profesor: int | None = None,
    ) -> list[Curso]:
        filtros = []
        params: list = []
        if codigo:
            filtros.append("LOWER(c.codigo) = LOWER(%s)")
            params.append(codigo.strip())
        if modalidad:
            filtros.append("LOWER(m.nombre) = LOWER(%s)")
            params.append(modalidad.strip())
        if id_profesor is not None:
            filtros.append("c.id_profesores = %s")
            params.append(id_profesor)

        where = f"WHERE {' AND '.join(filtros)}" if filtros else ""
        with self.conexion.transaccion() as conn, conn.cursor() as cur:
            cur.execute(f"{self._SELECT_BASE} {where} ORDER BY c.codigo", params)
            return [_mapear_curso(row) for row in cur.fetchall()]

    def crear(self, entidad: Curso) -> Curso:
        with self.conexion.transaccion() as conn, conn.cursor() as cur:
            cur.execute(
                """
                INSERT INTO cursos (id_profesores, id_modalidades, codigo, nombre, descripcion, duracion_horas)
                VALUES (%s, %s, %s, %s, %s, %s)
                RETURNING id_cursos
                """,
                (
                    entidad.profesor.id_profesor,
                    entidad.modalidad.id_modalidad,
                    entidad.codigo,
                    entidad.nombre,
                    entidad.descripcion,
                    entidad.duracion_horas,
                ),
            )
            id_curso = cur.fetchone()[0]
            return Curso(
                entidad.codigo,
                entidad.nombre,
                entidad.descripcion,
                entidad.duracion_horas,
                entidad.modalidad,
                entidad.profesor,
                id_curso=id_curso,
            )

    def actualizar(self, entidad: Curso) -> Curso:
        with self.conexion.transaccion() as conn, conn.cursor() as cur:
            cur.execute(
                """
                UPDATE cursos
                SET id_profesores = %s, id_modalidades = %s, codigo = %s,
                    nombre = %s, descripcion = %s, duracion_horas = %s
                WHERE id_cursos = %s
                """,
                (
                    entidad.profesor.id_profesor,
                    entidad.modalidad.id_modalidad,
                    entidad.codigo,
                    entidad.nombre,
                    entidad.descripcion,
                    entidad.duracion_horas,
                    entidad.id_curso,
                ),
            )
            if cur.rowcount == 0:
                raise NoEncontradoError("No se encontró el curso.")
            return entidad

    def eliminar(self, id_entidad: int) -> bool:
        with self.conexion.transaccion() as conn, conn.cursor() as cur:
            cur.execute("DELETE FROM cursos WHERE id_cursos = %s", (id_entidad,))
            return cur.rowcount > 0


class RepositorioInscripcionesPostgres(RepositorioInscripciones):
    _SELECT_BASE = """
        SELECT i.id_inscripciones, i.fecha, i.estado,
               a.id_aprendices, pa.id_personas, pa.nombre, pa.documento, pa.edad, a.contacto,
               c.id_cursos, c.codigo, c.nombre, c.descripcion, c.duracion_horas,
               m.id_modalidades, m.nombre,
               pr.id_profesores, pp.id_personas, pp.nombre, pp.documento, pp.edad,
               pr.profesion, pr.codigo, pr.especialidad
        FROM inscripciones i
        JOIN aprendices a ON a.id_aprendices = i.id_aprendices
        JOIN personas pa ON pa.id_personas = a.id_personas
        JOIN cursos c ON c.id_cursos = i.id_cursos
        JOIN modalidades m ON m.id_modalidades = c.id_modalidades
        JOIN profesores pr ON pr.id_profesores = c.id_profesores
        JOIN personas pp ON pp.id_personas = pr.id_personas
    """

    def __init__(self, conexion: ConexionPostgreSQL):
        self.conexion = conexion

    def _cargar_calificaciones(self, cur, ids_inscripcion: list[int]) -> dict[int, list[Calificacion]]:
        if not ids_inscripcion:
            return {}
        cur.execute(
            """
            SELECT id_calificaciones, id_inscripciones, numero, valor
            FROM calificaciones
            WHERE id_inscripciones = ANY(%s)
            ORDER BY id_inscripciones, numero
            """,
            (ids_inscripcion,),
        )
        agrupadas: dict[int, list[Calificacion]] = {}
        for row in cur.fetchall():
            nota = _mapear_calificacion(row)
            agrupadas.setdefault(nota.id_inscripcion, []).append(nota)
        return agrupadas

    def _construir_inscripciones(self, cur, rows: list[tuple]) -> list[Inscripcion]:
        notas_por_ins = self._cargar_calificaciones(cur, [row[0] for row in rows])
        resultado = []
        for row in rows:
            aprendiz = _mapear_aprendiz(row[3:9])
            curso = _mapear_curso(row[9:24])
            resultado.append(
                Inscripcion(
                    aprendiz=aprendiz,
                    curso=curso,
                    fecha=row[1],
                    estado=row[2],
                    id_inscripcion=row[0],
                    calificaciones=notas_por_ins.get(row[0], []),
                )
            )
        return resultado

    def obtener_por_id(self, id_entidad: int) -> Inscripcion | None:
        with self.conexion.transaccion() as conn, conn.cursor() as cur:
            cur.execute(f"{self._SELECT_BASE} WHERE i.id_inscripciones = %s", (id_entidad,))
            rows = cur.fetchall()
            if not rows:
                return None
            return self._construir_inscripciones(cur, rows)[0]

    def listar(self) -> list[Inscripcion]:
        return self.listar_filtradas()

    def buscar_por_aprendiz_y_curso(self, id_aprendiz: int, id_curso: int) -> Inscripcion | None:
        with self.conexion.transaccion() as conn, conn.cursor() as cur:
            cur.execute(
                f"{self._SELECT_BASE} WHERE i.id_aprendices = %s AND i.id_cursos = %s",
                (id_aprendiz, id_curso),
            )
            rows = cur.fetchall()
            if not rows:
                return None
            return self._construir_inscripciones(cur, rows)[0]

    def listar_filtradas(
        self,
        id_aprendiz: int | None = None,
        id_curso: int | None = None,
        estado: str | None = None,
    ) -> list[Inscripcion]:
        filtros = []
        params: list = []
        if id_aprendiz is not None:
            filtros.append("i.id_aprendices = %s")
            params.append(id_aprendiz)
        if id_curso is not None:
            filtros.append("i.id_cursos = %s")
            params.append(id_curso)
        if estado:
            filtros.append("LOWER(i.estado) = LOWER(%s)")
            params.append(estado.strip())

        where = f"WHERE {' AND '.join(filtros)}" if filtros else ""
        with self.conexion.transaccion() as conn, conn.cursor() as cur:
            cur.execute(
                f"{self._SELECT_BASE} {where} ORDER BY i.fecha DESC, i.id_inscripciones DESC",
                params,
            )
            return self._construir_inscripciones(cur, cur.fetchall())

    def crear(self, entidad: Inscripcion) -> Inscripcion:
        with self.conexion.transaccion() as conn, conn.cursor() as cur:
            cur.execute(
                """
                INSERT INTO inscripciones (id_aprendices, id_cursos, fecha, estado)
                VALUES (%s, %s, %s, %s)
                RETURNING id_inscripciones
                """,
                (
                    entidad.aprendiz.id_aprendiz,
                    entidad.curso.id_curso,
                    entidad.fecha,
                    entidad.estado,
                ),
            )
            id_ins = cur.fetchone()[0]
            return Inscripcion(
                aprendiz=entidad.aprendiz,
                curso=entidad.curso,
                fecha=entidad.fecha,
                estado=entidad.estado,
                id_inscripcion=id_ins,
            )

    def actualizar(self, entidad: Inscripcion) -> Inscripcion:
        with self.conexion.transaccion() as conn, conn.cursor() as cur:
            cur.execute(
                """
                UPDATE inscripciones
                SET estado = %s, fecha = %s
                WHERE id_inscripciones = %s
                """,
                (entidad.estado, entidad.fecha, entidad.id_inscripcion),
            )
            if cur.rowcount == 0:
                raise NoEncontradoError("No se encontró la inscripción.")
            return entidad

    def eliminar(self, id_entidad: int) -> bool:
        with self.conexion.transaccion() as conn, conn.cursor() as cur:
            cur.execute("DELETE FROM inscripciones WHERE id_inscripciones = %s", (id_entidad,))
            return cur.rowcount > 0


class RepositorioCalificacionesPostgres(RepositorioCalificaciones):
    def __init__(self, conexion: ConexionPostgreSQL):
        self.conexion = conexion

    def obtener_por_id(self, id_entidad: int) -> Calificacion | None:
        with self.conexion.transaccion() as conn, conn.cursor() as cur:
            cur.execute(
                """
                SELECT id_calificaciones, id_inscripciones, numero, valor
                FROM calificaciones
                WHERE id_calificaciones = %s
                """,
                (id_entidad,),
            )
            row = cur.fetchone()
            return _mapear_calificacion(row) if row else None

    def listar(self) -> list[Calificacion]:
        with self.conexion.transaccion() as conn, conn.cursor() as cur:
            cur.execute(
                """
                SELECT id_calificaciones, id_inscripciones, numero, valor
                FROM calificaciones
                ORDER BY id_calificaciones
                """
            )
            return [_mapear_calificacion(row) for row in cur.fetchall()]

    def listar_por_inscripcion(self, id_inscripcion: int) -> list[Calificacion]:
        with self.conexion.transaccion() as conn, conn.cursor() as cur:
            cur.execute(
                """
                SELECT id_calificaciones, id_inscripciones, numero, valor
                FROM calificaciones
                WHERE id_inscripciones = %s
                ORDER BY numero
                """,
                (id_inscripcion,),
            )
            return [_mapear_calificacion(row) for row in cur.fetchall()]

    def siguiente_numero(self, id_inscripcion: int) -> int:
        with self.conexion.transaccion() as conn, conn.cursor() as cur:
            cur.execute(
                "SELECT COALESCE(MAX(numero), 0) + 1 FROM calificaciones WHERE id_inscripciones = %s",
                (id_inscripcion,),
            )
            return cur.fetchone()[0]

    def crear(self, entidad: Calificacion) -> Calificacion:
        with self.conexion.transaccion() as conn, conn.cursor() as cur:
            cur.execute(
                """
                INSERT INTO calificaciones (id_inscripciones, numero, valor)
                VALUES (%s, %s, %s)
                RETURNING id_calificaciones
                """,
                (entidad.id_inscripcion, entidad.numero, entidad.valor),
            )
            id_cal = cur.fetchone()[0]
            return Calificacion(
                entidad.valor,
                numero=entidad.numero,
                id_calificacion=id_cal,
                id_inscripcion=entidad.id_inscripcion,
            )

    def actualizar(self, entidad: Calificacion) -> Calificacion:
        with self.conexion.transaccion() as conn, conn.cursor() as cur:
            cur.execute(
                """
                UPDATE calificaciones
                SET valor = %s
                WHERE id_calificaciones = %s
                """,
                (entidad.valor, entidad.id_calificacion),
            )
            if cur.rowcount == 0:
                raise NoEncontradoError("No se encontró la calificación.")
            return entidad

    def eliminar(self, id_entidad: int) -> bool:
        with self.conexion.transaccion() as conn, conn.cursor() as cur:
            cur.execute("DELETE FROM calificaciones WHERE id_calificaciones = %s", (id_entidad,))
            return cur.rowcount > 0
