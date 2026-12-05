from decimal import Decimal
import unittest

from src.domain import (
    Aprendiz,
    Calificacion,
    ConflictoError,
    NoEncontradoError,
    Persona,
    Profesor,
    ValidacionError,
)
from src.repositories import (
    RepositorioMemoriaAprendices,
    RepositorioMemoriaCalificaciones,
    RepositorioMemoriaCursos,
    RepositorioMemoriaInscripciones,
    RepositorioMemoriaModalidades,
    RepositorioMemoriaProfesores,
)
from src.services import GestionAcademica


def _crear_sistema_memoria() -> GestionAcademica:
    cal_repo = RepositorioMemoriaCalificaciones()
    return GestionAcademica(
        profesores=RepositorioMemoriaProfesores(),
        aprendices=RepositorioMemoriaAprendices(),
        modalidades=RepositorioMemoriaModalidades(),
        cursos=RepositorioMemoriaCursos(),
        inscripciones=RepositorioMemoriaInscripciones(cal_repo),
        calificaciones=cal_repo,
    )


class DomainAndSolidTest(unittest.TestCase):
    def test_pilares_poo_abstraccion_herencia_polimorfismo_y_encapsulamiento(self):
        # Abstracción: Persona no puede instanciarse directamente
        with self.assertRaises(TypeError):
            Persona("Base", "123", 25)

        profesor = Profesor("Ana Ruiz", "1001", 34, "Ingeniera", "PROF-01", "Python")
        aprendiz = Aprendiz("Carlos Gil", "2002", 20, "carlos@example.edu")

        # Herencia y polimorfismo
        self.assertIsInstance(profesor, Persona)
        self.assertIsInstance(aprendiz, Persona)
        self.assertEqual(profesor.obtener_rol(), "Profesor")
        self.assertEqual(aprendiz.obtener_rol(), "Aprendiz")
        self.assertIn("Especialidad: Python", profesor.mostrar_informacion())
        self.assertIn("Contacto: carlos@example.edu", aprendiz.mostrar_informacion())

        # Validaciones de dominio
        with self.assertRaises(ValidacionError):
            Profesor(" ", "1002", 30, "Ing", "P2", "BD")
        with self.assertRaises(ValidacionError):
            Aprendiz("Luis", "2003", 0, "luis@example.edu")
        with self.assertRaises(ValidacionError):
            Calificacion("5.5")
        with self.assertRaises(ValidacionError):
            Calificacion("-0.1")

    def test_flujo_completo_en_repositorio_memoria_lsp(self):
        sistema = _crear_sistema_memoria()
        prof = sistema.registrar_profesor("Laura Gómez", "9001", 38, "Matemática", "PR-90", "Datos")
        apr = sistema.registrar_aprendiz("Mateo Díaz", "8001", 21, "mateo@example.edu")
        curso = sistema.crear_curso(
            "CUR-100",
            "Bases de Datos",
            "Normalización y SQL",
            60,
            id_profesor=prof.id_profesor,
            modalidad_nombre="Formación titulada",
        )
        ins = sistema.inscribir_aprendiz(apr.id_aprendiz, curso.id_curso)

        # Con menos de 3 notas está Pendiente
        n1 = sistema.registrar_calificacion(ins.id_inscripcion, "3.5")
        sistema.registrar_calificacion(ins.id_inscripcion, "2.5")
        pendiente = sistema.rendimiento_por_inscripcion(ins.id_inscripcion)
        self.assertIsNone(pendiente["promedio"])
        self.assertEqual(pendiente["resultado"], "Pendiente")

        # Al completar 3 notas calcula promedio y aprobación
        sistema.registrar_calificacion(ins.id_inscripcion, "4.0")
        aprobado = sistema.rendimiento_por_inscripcion(ins.id_inscripcion)
        self.assertEqual(Decimal(aprobado["promedio"]), Decimal("3.33"))
        self.assertEqual(aprobado["resultado"], "Aprobado")

        # Modificar calificación y estado de inscripción
        sistema.modificar_calificacion(n1.id_calificacion, "1.0")
        sistema.actualizar_estado_inscripcion(ins.id_inscripcion, "Finalizada")
        reprobado = sistema.rendimiento_por_inscripcion(ins.id_inscripcion)
        self.assertEqual(Decimal(reprobado["promedio"]), Decimal("2.50"))
        self.assertEqual(reprobado["resultado"], "Reprobado")
        self.assertEqual(reprobado["estado"], "Finalizada")

        # Reglas de conflicto y no encontrado
        with self.assertRaises(ConflictoError):
            sistema.inscribir_aprendiz(apr.id_aprendiz, curso.id_curso)
        with self.assertRaises(ConflictoError):
            sistema.eliminar_profesor(prof.id_profesor)
        with self.assertRaises(NoEncontradoError):
            sistema.buscar_curso_por_id(99999)


if __name__ == "__main__":
    unittest.main()
