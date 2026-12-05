"""Punto de entrada para iniciar el servidor REST manual en Python."""

import os

from dotenv import load_dotenv

from src.api import crear_servidor

load_dotenv()


def main() -> None:
    host = os.getenv("API_HOST", "127.0.0.1")
    port = int(os.getenv("API_PORT", "8000"))
    servidor = crear_servidor(host=host, port=port)
    print(f"API REST de Gestión Académica escuchando en http://{host}:{port}")
    try:
        servidor.serve_forever()
    except KeyboardInterrupt:
        print("\nServidor detenido.")
    finally:
        servidor.server_close()


if __name__ == "__main__":
    main()
