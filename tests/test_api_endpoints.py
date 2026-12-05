import json
import threading
import unittest
from urllib import error, request

from src.api import crear_servidor
from src.repositories import ConexionPostgreSQL


class ApiEndpointsIntegrationTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.conexion = ConexionPostgreSQL()
        cls.servidor = crear_servidor(host="127.0.0.1", port=0, conexion=cls.conexion)
        cls.port = cls.servidor.server_address[1]
        cls.base_url = f"http://127.0.0.1:{cls.port}"
        cls.hilo = threading.Thread(target=cls.servidor.serve_forever, daemon=True)
        cls.hilo.start()

    @classmethod
    def tearDownClass(cls):
        cls.servidor.shutdown()
        cls.servidor.server_close()

    def setUp(self):
        self._limpiar()

    def tearDown(self):
        self._limpiar()

    def _limpiar(self):
        with self.conexion.transaccion() as conn, conn.cursor() as cur:
            cur.execute(
                "DELETE FROM inscripciones WHERE id_aprendices IN ("
                "SELECT a.id_aprendices FROM aprendices a "
                "JOIN personas p ON p.id_personas = a.id_personas "
                "WHERE p.documento LIKE 'API-%')"
            )
            cur.execute("DELETE FROM cursos WHERE codigo LIKE 'API-%'")
            cur.execute("DELETE FROM personas WHERE documento LIKE 'API-%'")

    def _request(self, metodo: str, ruta: str, data=None, raw_body: bytes | None = None):
        url = f"{self.base_url}{ruta}"
        body = raw_body
        headers = {}
        if data is not None:
            body = json.dumps(data).encode("utf-8")
            headers["Content-Type"] = "application/json"
        req = request.Request(url, data=body, headers=headers, method=metodo)
        try:
            with request.urlopen(req) as resp:
                contenido = resp.read().decode("utf-8")
                return resp.status, (json.loads(contenido) if contenido else None)
        except error.HTTPError as exc:
            contenido = exc.read().decode("utf-8")
            return exc.code, (json.loads(contenido) if contenido else None)

    def test_health_y_modalidades(self):
        code, body = self._request("GET", "/api/health")
        self.assertEqual(code, 200)
        self.assertEqual(body["status"], "ok")
        self.assertEqual(body["motor"], "postgresql")

        code, modalidades = self._request("GET", "/api/modalidades")
        self.assertEqual(code, 200)
        self.assertEqual(
            [m["nombre"] for m in modalidades],
            ["Formación titulada", "Formación complementaria"],
        )

    def test_flujo_completo_rest_crud_e_informes(self):
        # 1. Crear profesor y buscarlo por documento
        code, prof = self._request(
            "POST",
            "/api/profesores",
            {
                "nombre": "Andrés Mejía",
                "documento": "API-PROF-1",
                "edad": 42,
                "profesion": "Ingeniero de Software",
                "codigo": "API-P01",
                "especialidad": "Backend Python",
            },
        )
        self.assertEqual(code, 201)
        id_prof = prof["id_profesores"]

        code, profs = self._request("GET", "/api/profesores?documento=API-PROF-1")
        self.assertEqual(code, 200)
        self.assertEqual(len(profs), 1)
        self.assertEqual(profs[0]["codigo"], "API-P01")

        # 2. Crear y actualizar aprendiz
        code, apr = self._request(
            "POST",
            "/api/aprendices",
            {
                "nombre": "Valeria Cruz",
                "documento": "API-APR-1",
                "edad": 19,
                "contacto": "valeria@example.edu",
            },
        )
        self.assertEqual(code, 201)
        id_apr = apr["id_aprendices"]

        code, apr_upd = self._request(
            "PUT",
            f"/api/aprendices/{id_apr}",
            {
                "nombre": "Valeria Cruz",
                "documento": "API-APR-1",
                "edad": 20,
                "contacto": "vcruz@example.edu",
            },
        )
        self.assertEqual(code, 200)
        self.assertEqual(apr_upd["edad"], 20)

        # 3. Crear curso y consultar cursos del profesor
        code, curso = self._request(
            "POST",
            "/api/cursos",
            {
                "codigo": "API-CUR-1",
                "nombre": "Arquitectura REST Manual",
                "descripcion": "HTTP y PostgreSQL con Python estándar",
                "duracion_horas": 120,
                "modalidad": "Formación titulada",
                "id_profesor": id_prof,
            },
        )
        self.assertEqual(code, 201)
        id_curso = curso["id_cursos"]

        code, cursos_prof = self._request("GET", f"/api/profesores/{id_prof}/cursos")
        self.assertEqual(code, 200)
        self.assertEqual(len(cursos_prof["cursos"]), 1)

        # 4. Inscribir aprendiz (N:M) y registrar calificaciones
        code, ins = self._request(
            "POST",
            "/api/inscripciones",
            {"id_aprendiz": id_apr, "id_curso": id_curso},
        )
        self.assertEqual(code, 201)
        self.assertEqual(ins["estado"], "Activa")
        id_ins = ins["id_inscripciones"]

        self._request("POST", "/api/calificaciones", {"id_inscripcion": id_ins, "valor": 4.0})
        self._request("POST", "/api/calificaciones", {"id_inscripcion": id_ins, "valor": 3.5})
        code, notas_pend = self._request("GET", f"/api/inscripciones/{id_ins}/calificaciones")
        self.assertEqual(code, 200)
        self.assertIsNone(notas_pend["promedio"])
        self.assertEqual(notas_pend["resultado"], "Pendiente")

        code, nota3 = self._request(
            "POST", "/api/calificaciones", {"id_inscripcion": id_ins, "valor": 4.5}
        )
        self.assertEqual(code, 201)

        # 5. Modificar nota y actualizar estado de inscripción
        code, nota3_upd = self._request(
            "PATCH", f"/api/calificaciones/{nota3['id_calificaciones']}", {"valor": 4.5}
        )
        self.assertEqual(code, 200)
        self.assertEqual(nota3_upd["valor"], "4.50")

        code, ins_upd = self._request(
            "PATCH", f"/api/inscripciones/{id_ins}", {"estado": "Finalizada"}
        )
        self.assertEqual(code, 200)
        self.assertEqual(ins_upd["estado"], "Finalizada")
        self.assertEqual(ins_upd["promedio"], "4.00")
        self.assertEqual(ins_upd["resultado"], "Aprobado")

        # 6. Consultar endpoints de rendimiento e informe del curso
        code, rend_apr = self._request("GET", f"/api/aprendices/{id_apr}/rendimiento")
        self.assertEqual(code, 200)
        self.assertEqual(rend_apr["total_inscripciones"], 1)

        code, informe = self._request("GET", f"/api/cursos/{id_curso}/informe")
        self.assertEqual(code, 200)
        self.assertEqual(informe["resumen"]["aprobados"], 1)

        code, inscritos = self._request("GET", f"/api/cursos/{id_curso}/aprendices")
        self.assertEqual(code, 200)
        self.assertEqual(len(inscritos["aprendices"]), 1)

        # 7. Eliminar inscripción (204) y verificar limpieza
        code, _ = self._request("DELETE", f"/api/inscripciones/{id_ins}")
        self.assertEqual(code, 204)
        code, _ = self._request("GET", f"/api/inscripciones/{id_ins}")
        self.assertEqual(code, 404)

    def test_manejo_errores_400_404_405_y_409(self):
        # 400 por JSON mal formado
        code, body = self._request(
            "POST", "/api/profesores", raw_body=b"{json_invalido"
        )
        self.assertEqual(code, 400)
        self.assertIn("error", body)

        # 404 por ruta y por recurso inexistente
        code, _ = self._request("GET", "/api/no-existe")
        self.assertEqual(code, 404)
        code, _ = self._request("GET", "/api/profesores/999999")
        self.assertEqual(code, 404)

        # 405 por método no permitido en ruta válida
        code, _ = self._request("DELETE", "/api/health")
        self.assertEqual(code, 405)

        # 409 por duplicado y por restricción referencial
        code, prof = self._request(
            "POST",
            "/api/profesores",
            {
                "nombre": "Rosa Díaz",
                "documento": "API-PROF-2",
                "edad": 33,
                "profesion": "Ing",
                "codigo": "API-P02",
                "especialidad": "SQL",
            },
        )
        self.assertEqual(code, 201)
        code, _ = self._request(
            "POST",
            "/api/profesores",
            {
                "nombre": "Otra",
                "documento": "API-PROF-2",
                "edad": 35,
                "profesion": "Ing",
                "codigo": "API-P99",
                "especialidad": "SQL",
            },
        )
        self.assertEqual(code, 409)

        code, curso = self._request(
            "POST",
            "/api/cursos",
            {
                "codigo": "API-CUR-2",
                "nombre": "SQL Avanzado",
                "descripcion": "Índices y vistas",
                "duracion_horas": 40,
                "modalidad": "Formación complementaria",
                "id_profesor": prof["id_profesores"],
            },
        )
        self.assertEqual(code, 201)

        code, _ = self._request("DELETE", f"/api/profesores/{prof['id_profesores']}")
        self.assertEqual(code, 409)

        # Limpieza ordenada
        code, _ = self._request("DELETE", f"/api/cursos/{curso['id_cursos']}")
        self.assertEqual(code, 204)
        code, _ = self._request("DELETE", f"/api/profesores/{prof['id_profesores']}")
        self.assertEqual(code, 204)


if __name__ == "__main__":
    unittest.main()
