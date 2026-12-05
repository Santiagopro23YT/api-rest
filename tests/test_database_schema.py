from decimal import Decimal
import os
from pathlib import Path
import unittest

from dotenv import load_dotenv
import psycopg
from psycopg import errors


ROOT_DIR = Path(__file__).resolve().parent.parent
SCHEMA_PATH = ROOT_DIR / "sql" / "schema.sql"
load_dotenv(ROOT_DIR / ".env")


def _get_connection():
    return psycopg.connect(
        host=os.getenv("DB_HOST", "127.0.0.1"),
        port=int(os.getenv("DB_PORT", "5432")),
        dbname=os.getenv("DB_NAME", "gestion_academica"),
        user=os.getenv("DB_USER", "postgres"),
        password=os.getenv("DB_PASSWORD", "postgres"),
    )


class DatabaseSchemaCRUDTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.schema_sql = SCHEMA_PATH.read_text(encoding="utf-8")
        with _get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(cls.schema_sql)
            conn.commit()

    def setUp(self):
        self.conn = _get_connection()
        self.cur = self.conn.cursor()
        # Aislar cada prueba usando un prefijo único y limpiar al final
        self._limpiar_datos_prueba()

    def tearDown(self):
        self.conn.rollback()
        self._limpiar_datos_prueba()
        self.cur.close()
        self.conn.close()

    def _limpiar_datos_prueba(self):
        self.cur.execute(
            "DELETE FROM inscripciones WHERE id_aprendices IN ("
            "SELECT a.id_aprendices FROM aprendices a "
            "JOIN personas p ON p.id_personas = a.id_personas "
            "WHERE p.documento LIKE 'TEST-%')"
        )
        self.cur.execute(
            "DELETE FROM cursos WHERE codigo LIKE 'TEST-%'"
        )
        self.cur.execute(
            "DELETE FROM personas WHERE documento LIKE 'TEST-%'"
        )
        self.conn.commit()

    def _crear_profesor(self, documento="TEST-PROF-1", codigo="TEST-P01"):
        self.cur.execute(
            """
            INSERT INTO personas (nombre, documento, edad)
            VALUES (%s, %s, %s)
            RETURNING id_personas
            """,
            ("Docente Prueba", documento, 35),
        )
        id_persona = self.cur.fetchone()[0]
        self.cur.execute(
            """
            INSERT INTO profesores (id_personas, profesion, codigo, especialidad)
            VALUES (%s, %s, %s, %s)
            RETURNING id_profesores
            """,
            (id_persona, "Ingeniero de Sistemas", codigo, "Bases de Datos"),
        )
        return id_persona, self.cur.fetchone()[0]

    def _crear_aprendiz(self, documento="TEST-APR-1"):
        self.cur.execute(
            """
            INSERT INTO personas (nombre, documento, edad)
            VALUES (%s, %s, %s)
            RETURNING id_personas
            """,
            ("Aprendiz Prueba", documento, 20),
        )
        id_persona = self.cur.fetchone()[0]
        self.cur.execute(
            """
            INSERT INTO aprendices (id_personas, contacto)
            VALUES (%s, %s)
            RETURNING id_aprendices
            """,
            (id_persona, "aprendiz@example.edu"),
        )
        return id_persona, self.cur.fetchone()[0]

    def _obtener_modalidad_id(self, nombre="Formación titulada"):
        self.cur.execute(
            "SELECT id_modalidades FROM modalidades WHERE nombre = %s",
            (nombre,),
        )
        row = self.cur.fetchone()
        self.assertIsNotNone(row)
        return row[0]

    def test_tablas_y_modalidades_iniciales_existen(self):
        self.cur.execute(
            """
            SELECT table_name
            FROM information_schema.tables
            WHERE table_schema = 'public'
            ORDER BY table_name
            """
        )
        tablas = {row[0] for row in self.cur.fetchall()}
        esperadas = {
            "personas",
            "profesores",
            "aprendices",
            "modalidades",
            "cursos",
            "inscripciones",
            "calificaciones",
        }
        self.assertTrue(esperadas.issubset(tablas))

        self.cur.execute("SELECT nombre FROM modalidades ORDER BY nombre")
        modalidades = [row[0] for row in self.cur.fetchall()]
        self.assertEqual(
            modalidades,
            ["Formación complementaria", "Formación titulada"],
        )

    def test_crud_completo_y_reglas_de_integridad(self):
        _, id_profesor = self._crear_profesor()
        _, id_aprendiz = self._crear_aprendiz()
        id_modalidad = self._obtener_modalidad_id("Formación titulada")

        # CREATE curso
        self.cur.execute(
            """
            INSERT INTO cursos (id_profesores, id_modalidades, codigo, nombre, descripcion, duracion_horas)
            VALUES (%s, %s, %s, %s, %s, %s)
            RETURNING id_cursos
            """,
            (
                id_profesor,
                id_modalidad,
                "TEST-CUR-1",
                "PostgreSQL Relacional",
                "Diseño y normalización 1FN-3FN",
                80,
            ),
        )
        id_curso = self.cur.fetchone()[0]

        # CREATE inscripcion (N:M)
        self.cur.execute(
            """
            INSERT INTO inscripciones (id_aprendices, id_cursos, estado)
            VALUES (%s, %s, %s)
            RETURNING id_inscripciones
            """,
            (id_aprendiz, id_curso, "Activa"),
        )
        id_inscripcion = self.cur.fetchone()[0]

        # CREATE calificaciones
        for num, nota in [(1, Decimal("4.00")), (2, Decimal("3.50")), (3, Decimal("4.50"))]:
            self.cur.execute(
                """
                INSERT INTO calificaciones (id_inscripciones, numero, valor)
                VALUES (%s, %s, %s)
                """,
                (id_inscripcion, num, nota),
            )

        # READ con JOIN verificando relaciones
        self.cur.execute(
            """
            SELECT p_apr.nombre, c.codigo, m.nombre, i.estado, COUNT(cal.id_calificaciones), AVG(cal.valor)
            FROM inscripciones i
            JOIN aprendices a ON a.id_aprendices = i.id_aprendices
            JOIN personas p_apr ON p_apr.id_personas = a.id_personas
            JOIN cursos c ON c.id_cursos = i.id_cursos
            JOIN modalidades m ON m.id_modalidades = c.id_modalidades
            JOIN calificaciones cal ON cal.id_inscripciones = i.id_inscripciones
            WHERE i.id_inscripciones = %s
            GROUP BY p_apr.nombre, c.codigo, m.nombre, i.estado
            """,
            (id_inscripcion,),
        )
        row = self.cur.fetchone()
        self.assertEqual(row[0], "Aprendiz Prueba")
        self.assertEqual(row[1], "TEST-CUR-1")
        self.assertEqual(row[2], "Formación titulada")
        self.assertEqual(row[3], "Activa")
        self.assertEqual(row[4], 3)
        self.assertEqual(row[5].quantize(Decimal("0.01")), Decimal("4.00"))

        # UPDATE estado de inscripcion y valor de calificacion
        self.cur.execute(
            "UPDATE inscripciones SET estado = %s WHERE id_inscripciones = %s",
            ("Finalizada", id_inscripcion),
        )
        self.cur.execute(
            "UPDATE calificaciones SET valor = %s WHERE id_inscripciones = %s AND numero = 2",
            (Decimal("4.25"), id_inscripcion),
        )
        self.cur.execute(
            "SELECT estado FROM inscripciones WHERE id_inscripciones = %s",
            (id_inscripcion,),
        )
        self.assertEqual(self.cur.fetchone()[0], "Finalizada")

        # DELETE inscripcion verifica ON DELETE CASCADE sobre calificaciones
        self.cur.execute(
            "DELETE FROM inscripciones WHERE id_inscripciones = %s",
            (id_inscripcion,),
        )
        self.cur.execute(
            "SELECT COUNT(*) FROM calificaciones WHERE id_inscripciones = %s",
            (id_inscripcion,),
        )
        self.assertEqual(self.cur.fetchone()[0], 0)
        self.conn.commit()

    def test_restricciones_check_unique_y_restrict(self):
        _, id_profesor = self._crear_profesor(documento="TEST-PROF-2", codigo="TEST-P02")
        _, id_aprendiz = self._crear_aprendiz(documento="TEST-APR-2")
        id_modalidad = self._obtener_modalidad_id()
        self.conn.commit()

        # Documento duplicado (UNIQUE)
        with self.assertRaises(errors.UniqueViolation):
            self.cur.execute(
                "INSERT INTO personas (nombre, documento, edad) VALUES (%s, %s, %s)",
                ("Duplicado", "TEST-PROF-2", 30),
            )
        self.conn.rollback()

        # Edad inválida (CHECK edad > 0)
        with self.assertRaises(errors.CheckViolation):
            self.cur.execute(
                "INSERT INTO personas (nombre, documento, edad) VALUES (%s, %s, %s)",
                ("Edad Cero", "TEST-EDAD-0", 0),
            )
        self.conn.rollback()

        # Crear curso válido
        self.cur.execute(
            """
            INSERT INTO cursos (id_profesores, id_modalidades, codigo, nombre, descripcion, duracion_horas)
            VALUES (%s, %s, %s, %s, %s, %s)
            RETURNING id_cursos
            """,
            (id_profesor, id_modalidad, "TEST-CUR-2", "Python POO", "Curso base", 40),
        )
        id_curso = self.cur.fetchone()[0]
        self.cur.execute(
            "INSERT INTO inscripciones (id_aprendices, id_cursos, estado) VALUES (%s, %s, %s) RETURNING id_inscripciones",
            (id_aprendiz, id_curso, "Activa"),
        )
        id_inscripcion = self.cur.fetchone()[0]
        self.conn.commit()

        # Inscripción duplicada (UNIQUE aprendizaje + curso)
        with self.assertRaises(errors.UniqueViolation):
            self.cur.execute(
                "INSERT INTO inscripciones (id_aprendices, id_cursos, estado) VALUES (%s, %s, %s)",
                (id_aprendiz, id_curso, "Activa"),
            )
        self.conn.rollback()

        # Calificación fuera de rango (CHECK valor 0..5)
        with self.assertRaises(errors.CheckViolation):
            self.cur.execute(
                "INSERT INTO calificaciones (id_inscripciones, numero, valor) VALUES (%s, %s, %s)",
                (id_inscripcion, 1, Decimal("5.50")),
            )
        self.conn.rollback()

        # Borrado restringido (ON DELETE RESTRICT) de profesor con cursos asignados
        with self.assertRaises(errors.ForeignKeyViolation):
            self.cur.execute(
                "DELETE FROM profesores WHERE id_profesores = %s",
                (id_profesor,),
            )
        self.conn.rollback()

        # Borrado restringido (ON DELETE RESTRICT) de curso con inscripciones
        with self.assertRaises(errors.ForeignKeyViolation):
            self.cur.execute(
                "DELETE FROM cursos WHERE id_cursos = %s",
                (id_curso,),
            )
        self.conn.rollback()


if __name__ == "__main__":
    unittest.main()
