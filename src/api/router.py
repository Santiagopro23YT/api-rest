"""Enrutador HTTP manual basado en expresiones regulares (sin frameworks)."""

from dataclasses import dataclass
import re
from typing import Callable


@dataclass(frozen=True)
class Ruta:
    metodo: str
    patron: re.Pattern
    handler: Callable


class Router:
    """Registra rutas HTTP y resuelve coincidencias con parámetros nombrados."""

    def __init__(self):
        self._rutas: list[Ruta] = []

    def registrar(self, metodo: str, plantilla: str, handler: Callable) -> None:
        regex_str = re.sub(r"\{([a-zA-Z_][a-zA-Z0-9_]*)\}", r"(?P<\1>[^/]+)", plantilla)
        patron = re.compile(f"^{regex_str}/?$")
        self._rutas.append(Ruta(metodo=metodo.upper(), patron=patron, handler=handler))

    def resolver(self, metodo: str, ruta: str) -> tuple[Callable | None, dict[str, str], bool]:
        """Retorna (handler, params, ruta_existe_para_otro_metodo)."""
        ruta_coincide = False
        metodo_upper = metodo.upper()
        for item in self._rutas:
            match = item.patron.match(ruta)
            if match:
                ruta_coincide = True
                if item.metodo == metodo_upper:
                    return item.handler, match.groupdict(), True
        return None, {}, ruta_coincide
