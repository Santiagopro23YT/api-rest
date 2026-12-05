from decimal import Decimal
import unittest

from src.domain import ConflictoError, NoEncontradoError, ValidacionError
from src.repositories import (
    ConexionPostgreSQL,
    RepositorioAprendicesPostgres,
    RepositorioCalificacionesPostgres,
    RepositorioCursosPostgres,
    RepositorioInscripcionesPostgres,
    RepositorioModalidadesPostgres,
    RepositorioProfesoresPostgres,
)
from src.services import GestionAcademica


def _crear_sistema_postgres() -> tuple[ConexionPostgreSQL, GestionAcademica]:
    conexion = ConexionPostgreSQL()
    sistema = GestionAcademica(
        profesores=RepositorioProfesoresPostgres(conexion),
        aprendices=RepositorioAprendicesPostgres(conexion),
        modalidades=RepositorioModalidadesPostgres(conexion),
        cursos=RepositorioCursosPostgres(conexion),
        inscripciones=RepositorioInscripcionesPostgres(conexion),
        calificaciones=RepositorioCalificacionesPostgres(conexion),
    )
    return conexion, sistema


class PostgresRepositoriesIntegrationTest(unittest.TestCase):
    def setUp(self):
        self.conexion, self.sistema = _crear_sistema_postgres()
        self._limpiar()

    def tearDown(self):
        self._limpiar()

    def _limpiar(self):
        with self.conexion.transaccion() as conn, conn.cursor() as cur:
            cur.execute(
                "DELETE FROM inscripciones WHERE id_aprendices IN ("
                "SELECT a.id_aprendices FROM aprendices a "
                "JOIN personas p ON p.id_personas = a.id_personas "
                "WHERE p.documento LIKE 'SVC-%')"
            )
            cur.execute("DELETE FROM cursos WHERE codigo LIKE 'SVC-%'")
            cur.execute("DELETE FROM personas WHERE documento LIKE 'SVC-%'")

    def test_persistencia_entre_instancias_y_informes_academicos(self):
        prof = self.sistema.registrar_profesor(
            "Elena Torres", "SVC-PROF-1", 40, "Ingeniera", "SVC-P01", "Arquitectura"
        )
        apr = self.sistema.registrar_aprendiz(
            "Julián Soto", "SVC-APR-1", 22, "julian@example.edu"
        )
        curso = self.sistema.crear_curso(
            "SVC-CUR-1",
            "API REST Python",
            "Diseño sin frameworks automáticos",
            90,
            id_profesor=prof.id_profesor,
            modalidad_nombre="Formación complementaria",
        )
        ins = self.sistema.inscribir_aprendiz(apr.id_aprendiz, curso.id_curso)
        self.sistema.registrar_calificacion(ins.id_inscripcion, Decimal("4.00"))
        self.sistema.registrar_calificacion(ins.id_inscripcion, Decimal("3.50"))
        n3 = self.sistema.registrar_calificacion(ins.id_inscripcion, Decimal("4.50"))

        # Nueva instancia completamente independiente lee los datos persistidos en PostgreSQL
        _, nuevo_sistema = _crear_sistema_postgres()
        prof_leido = nuevo_sistema.buscar_profesor_por_documento("SVC-PROF-1")
        self.assertEqual(prof_leido.codigo, "SVC-P01")

        rendimiento = nuevo_sistema.rendimiento_por_aprendiz(apr.id_aprendiz)
        self.assertEqual(rendimiento["total_inscripciones"], 1)
        self.assertEqual(Decimal(rendimiento["registros"][0]["promedio"]), Decimal("4.00"))
        self.assertEqual(rendimiento["registros"][0]["resultado"], "Aprobado")

        # Actualizar calificación y estado (4.00 + 3.50 + 1.00) / 3 = 2.83 -> Reprobado
        nuevo_sistema.modificar_calificacion(n3.id_calificacion, Decimal("1.00"))
        nuevo_sistema.actualizar_estado_inscripcion(ins.id_inscripcion, "Finalizada")

        informe = nuevo_sistema.informe_por_curso(curso.id_curso)
        self.assertEqual(informe["total_inscritos"], 1)
        self.assertEqual(informe["resumen"]["reprobados"], 1)
        self.assertEqual(informe["estudiantes"][0]["estado"], "Finalizada")

    def test_conflictos_y_validaciones_en_postgres(self):
        prof = self.sistema.registrar_profesor(
            "Mario Vera", "SVC-PROF-2", 36, "Licenciado", "SVC-P02", "SQL"
        )
        with self.assertRaises(ConflictoError):
            self.sistema.registrar_profesor(
                "Duplicado", "SVC-PROF-2", 30, "Lic", "SVC-P99", "SQL"
            )

        with self.assertRaises(ValidacionError):
            self.sistema.registrar_aprendiz("Sin edad", "SVC-APR-ERR", 0, "c@example.edu")

        curso = self.sistema.crear_curso(
            "SVC-CUR-2",
            "PostgreSQL",
            "Consultas y diseño",
            50,
            id_profesor=prof.id_profesor,
            modalidad_nombre="Formación titulada",
        )
        with self.assertRaises(ConflictoError):
            self.sistema.eliminar_profesor(prof.id_profesor)

        with self.assertRaises(NoEncontradoError):
            self.sistema.buscar_inscripcion_por_id(999999)

        # Limpieza ordenada respetando restricciones referenciales
        self.sistema.eliminar_curso(curso.id_curso)
        self.sistema.eliminar_profesor(prof.id_profesor)


if __name__ == "__main__":
    unittest.main()
