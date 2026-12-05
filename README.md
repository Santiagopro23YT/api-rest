# API REST — Sistema de Gestión Académica

Migración del aplicativo de consola [`sistema-gestion-academica`](https://github.com/Santiagopro23YT/sistema-gestion-academica) hacia **PostgreSQL 16** (3FN) y una **API REST manual en Python** (`http.server`, `json` y `psycopg`, sin frameworks automáticos), conservando POO y SOLID.

## Objetivo y fases

| Fase | Alcance principal | Estado |
|---|---|---|
| **1. Análisis y diseño de BD** | 7 entidades (`personas`, `profesores`, `aprendices`, `modalidades`, `cursos`, `inscripciones`, `calificaciones`), MER, modelo relacional, diccionario y 1FN–3FN. | Completado ([MER.png](docs/evidencias/MER.png), [sustentaciones.md](docs/evidencias/sustentaciones.md)) |
| **2. BD relacional y capa de datos** | Esquema DDL en PostgreSQL 16, repositorios persistentes e inyección de dependencias (`domain`, `repositories`, `services`). | Completado ([schema.sql](sql/schema.sql), `src/`) |
| **3. API REST manual y evidencias** | Servidor HTTP/JSON estándar con códigos `200`, `201`, `204`, `400`, `404`, `405`, `409`, `500` y capturas en ejecución. | Completado (`src/api/`, [main.py](main.py), [`docs/evidencias/`](docs/evidencias/)) |

## Ejecución local

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
docker compose up -d --wait
python main.py
```

Servidor disponible en `http://127.0.0.1:8000` (con persistencia en el volumen Docker `postgres_api_rest_data`).

## Endpoints y arquitectura

| Módulo | Rutas | Métodos |
|---|---|---|
| **Salud** | `/api/health` | `GET` |
| **Modalidades** | `/api/modalidades` | `GET` |
| **Profesores** | `/api/profesores` · `/api/profesores/{id}` · `/api/profesores/{id}/cursos` | `GET`, `POST`, `PUT`, `DELETE` |
| **Aprendices** | `/api/aprendices` · `/api/aprendices/{id}` · `/api/aprendices/{id}/cursos` · `/api/aprendices/{id}/rendimiento` | `GET`, `POST`, `PUT`, `DELETE` |
| **Cursos** | `/api/cursos` · `/api/cursos/{id}` · `/api/cursos/{id}/aprendices` · `/api/cursos/{id}/informe` | `GET`, `POST`, `PUT`, `DELETE` |
| **Inscripciones** | `/api/inscripciones` · `/api/inscripciones/{id}` · `/api/inscripciones/{id}/calificaciones` | `GET`, `POST`, `PATCH`, `DELETE` |
| **Calificaciones** | `/api/calificaciones` · `/api/calificaciones/{id}` | `GET`, `POST`, `PUT`, `PATCH`, `DELETE` |

- **Capas:** [`sql/schema.sql`](sql/schema.sql) (BD 3FN), `src/domain/` (POO), `src/repositories/` (SOLID + `psycopg`), `src/services/` (casos de uso) y `src/api/` + [`main.py`](main.py) (`ThreadingHTTPServer`).
- **Ejemplo rápido:** `curl http://127.0.0.1:8000/api/health`

## Documentación y evidencias

| Recurso | Descripción |
|---|---|
| [Esquema SQL](sql/schema.sql) | DDL PostgreSQL 16 de las 7 tablas, `PK`, `FK`, `UNIQUE`, `CHECK` e índices. |
| [Diagrama MER](docs/evidencias/MER.png) | Diagrama entidad-relación con claves y cardinalidades `1:1` / `1:N`. |
| [Sustentaciones](docs/evidencias/sustentaciones.md) | Resumen de análisis inicial, entidades, modelo relacional, 1FN–3FN y arquitectura. |
| [Flujo de trabajo](CONTRIBUTING.md) | Ramas (`<rama>` → `dev` → `qa` → `main`), `git worktree` y Pull Requests. |
| [Convenciones de commits](docs/COMMITS.md) | Conventional Commits y autoría exclusiva de `@Santiagopro23YT`. |
| [Historial de cambios](CHANGELOG.md) | Cobertura de requerimientos (RF/RNF) y entregas publicadas. |
| Evidencias `01` a `07` en [`docs/evidencias/`](docs/evidencias/) | Volumen Docker (`01`), tablas PostgreSQL (`02`), API en ejecución (`03`–`06`) y persistencia tras reinicio (`07`). |
