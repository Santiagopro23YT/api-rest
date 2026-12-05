"""Servidor HTTP/JSON manual construido con http.server (sin frameworks)."""

from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
from urllib.parse import parse_qs, urlparse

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

from .handlers import ControladorAcademico
from .router import Router


def _construir_manejador(router: Router):
    class AcademicoHTTPHandler(BaseHTTPRequestHandler):
        def log_message(self, format, *args):
            # Silencia salida por petición en consola/pruebas salvo errores explícitos
            return

        def _enviar_json(self, status_code: int, payload) -> None:
            self.send_response(status_code)
            self.send_header("Access-Control-Allow-Origin", "*")
            self.send_header("Access-Control-Allow-Methods", "GET, POST, PUT, PATCH, DELETE, OPTIONS")
            self.send_header("Access-Control-Allow-Headers", "Content-Type")
            if status_code == 204 or payload is None:
                self.end_headers()
                return
            cuerpo = json.dumps(payload, ensure_ascii=False).encode("utf-8")
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(cuerpo)))
            self.end_headers()
            self.wfile.write(cuerpo)

        def _leer_json(self) -> dict:
            longitud = int(self.headers.get("Content-Length", "0") or 0)
            if longitud == 0:
                return {}
            crudo = self.rfile.read(longitud)
            try:
                datos = json.loads(crudo.decode("utf-8"))
            except (UnicodeDecodeError, json.JSONDecodeError) as exc:
                raise ValidacionError("El cuerpo de la petición debe ser JSON válido.") from exc
            if not isinstance(datos, dict):
                raise ValidacionError("El cuerpo JSON debe ser un objeto.")
            return datos

        def _despachar(self, metodo: str) -> None:
            parsed = urlparse(self.path)
            handler, params, ruta_existe = router.resolver(metodo, parsed.path)
            if handler is None:
                if ruta_existe:
                    self._enviar_json(405, {"error": "Método HTTP no permitido."})
                else:
                    self._enviar_json(404, {"error": "Ruta no encontrada."})
                return

            try:
                body = self._leer_json() if metodo in ("POST", "PUT", "PATCH") else {}
                query = parse_qs(parsed.query)
                status_code, payload = handler(params, query, body)
                self._enviar_json(status_code, payload)
            except ValidacionError as exc:
                self._enviar_json(400, {"error": str(exc)})
            except NoEncontradoError as exc:
                self._enviar_json(404, {"error": str(exc)})
            except ConflictoError as exc:
                self._enviar_json(409, {"error": str(exc)})
            except Exception as exc:
                self._enviar_json(500, {"error": f"Error interno del servidor: {exc}"})

        def do_OPTIONS(self):
            self._enviar_json(204, None)

        def do_GET(self):
            self._despachar("GET")

        def do_POST(self):
            self._despachar("POST")

        def do_PUT(self):
            self._despachar("PUT")

        def do_PATCH(self):
            self._despachar("PATCH")

        def do_DELETE(self):
            self._despachar("DELETE")

    return AcademicoHTTPHandler


def construir_sistema_postgres(
    conexion: ConexionPostgreSQL | None = None,
) -> tuple[ConexionPostgreSQL, GestionAcademica]:
    """Ensambla GestionAcademica con repositorios PostgreSQL mediante inyección de dependencias."""
    conn = conexion or ConexionPostgreSQL()
    sistema = GestionAcademica(
        profesores=RepositorioProfesoresPostgres(conn),
        aprendices=RepositorioAprendicesPostgres(conn),
        modalidades=RepositorioModalidadesPostgres(conn),
        cursos=RepositorioCursosPostgres(conn),
        inscripciones=RepositorioInscripcionesPostgres(conn),
        calificaciones=RepositorioCalificacionesPostgres(conn),
    )
    return conn, sistema


def crear_servidor(
    host: str = "127.0.0.1",
    port: int = 8000,
    sistema: GestionAcademica | None = None,
    conexion: ConexionPostgreSQL | None = None,
) -> ThreadingHTTPServer:
    """Crea la instancia ThreadingHTTPServer lista para atender peticiones REST."""
    if sistema is None:
        conexion, sistema = construir_sistema_postgres(conexion)
    router = Router()
    controlador = ControladorAcademico(sistema=sistema, conexion=conexion)
    controlador.registrar_rutas(router)
    handler_cls = _construir_manejador(router)
    return ThreadingHTTPServer((host, port), handler_cls)
