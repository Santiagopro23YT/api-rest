# API REST — Sistema de Gestión Académica

Migración progresiva del aplicativo de consola [`sistema-gestion-academica`](https://github.com/Santiagopro23YT/sistema-gestion-academica) —desarrollado en Python con programación orientada a objetos (POO), principios SOLID y almacenamiento temporal en memoria— hacia una arquitectura con **base de datos relacional persistente** y **API REST en Python sin frameworks automáticos**.

- **Repositorio base (sistema actual de consola):** https://github.com/Santiagopro23YT/sistema-gestion-academica
- **Repositorio destino (migración progresiva):** https://github.com/Santiagopro23YT/api-rest

## Problema y objetivo

El aplicativo original de consola almacena la información en diccionarios en memoria (`RepositorioMemoria`), por lo que los datos desaparecen al cerrar el programa, no existe historial persistente ni restricciones relacionales a nivel de base de datos, y sus operaciones están acopladas a menús interactivos en terminal.

El objetivo de este proyecto es transformar progresivamente esa solución en un sistema con:

1. **Persistencia permanente** en una base de datos relacional normalizada hasta Tercera Forma Normal (3FN).
2. **Conservación de la lógica de negocio** y del diseño orientado a objetos (4 pilares de POO y 5 principios SOLID).
3. **API REST manual en Python** (usando la biblioteca estándar `http.server` y `json`, conectada a **PostgreSQL** mediante el driver `psycopg`, sin frameworks que resuelvan automáticamente la implementación) para ser consumida por distintos clientes.

## Alcance funcional

| Módulo | Funcionalidades |
|---|---|
| **Profesores** | Registrar, consultar, listar y buscar profesores (por documento o código). |
| **Aprendices** | Registrar, consultar, listar y buscar aprendices (por documento). |
| **Cursos** | Crear cursos, consultar información, filtrar por modalidad y asignar profesor responsable. |
| **Inscripciones** | Inscribir aprendices en cursos (relación N:M), consultar inscripciones y gestionar estados (`Activa`, `Retirada`, `Finalizada`). |
| **Calificaciones** | Registrar, modificar y consultar notas (`0.0` a `5.0`) asociadas a una inscripción. |
| **Rendimiento académico** | Calcular promedios (mínimo 3 calificaciones), determinar resultado (`Pendiente`, `Aprobado` ≥ `3.0`, `Reprobado`) y generar informes por aprendiz y por curso. |

## Fases de desarrollo

| Fase | Alcance | Estado |
|---|---|---|
| **Fase 1: Análisis y diseño de BD** | Auditoría de `sistema-gestion-academica`, identificación de entidades (`Persona`, `Profesor`, `Aprendiz`, `Curso`, `Modalidad`, `Inscripcion`, `Calificacion`), MER, modelo relacional, diccionario de datos, normalización (1FN–3FN) y justificación del SGBD. | Documentado |
| **Fase 2: BD relacional y capa de datos** | Script DDL SQL para PostgreSQL, creación de tablas y restricciones, pruebas CRUD en BD y repositorios persistentes en Python reemplazando `RepositorioMemoria`. | Completado (`sql/`, `src/domain/`, `src/repositories/`, `src/services/`) |
| **Fase 3: API REST manual y evidencias** | Servidor HTTP/JSON en Python estándar, endpoints REST, códigos HTTP (`200`, `201`, `400`, `404`, `409`, `500`) y evidencias en ejecución en `docs/evidencias/`. | Completado (`src/api/`, `main.py`, `docs/evidencias/`) |

## Tecnologías y restricciones técnicas

- **Lenguaje:** Python 3.12+ (programación orientada a objetos y principios SOLID).
- **Base de datos relacional:** **PostgreSQL 16** (con driver `psycopg` y despliegue mediante Docker Compose o instancia local), elegida por su robustez transaccional ACID, integridad referencial estricta (`1:1`, `1:N` y `N:M`), restricciones `CHECK`/`UNIQUE` y precisión decimal exacta (`NUMERIC(3, 2)`).
- **API REST:** Implementación manual con biblioteca estándar de Python (`http.server`, `urllib.parse`, `json`), sin frameworks que automaticen rutas, serialización o CRUD.
- **Control de versiones:** Git y GitHub con flujo por ramas (`dev`, `qa`, `main`) y desarrollo individual por `@Santiagopro23YT`.

## Ejecución local de PostgreSQL 16 y la API REST

1. Crea y activa el entorno virtual en la raíz del proyecto e instala dependencias (`psycopg[binary]` y `python-dotenv`, sin frameworks web):
   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```
2. Copia `.env.example` a `.env`:
   ```powershell
   Copy-Item .env.example .env
   ```
3. Levanta PostgreSQL 16 con volumen persistente (`postgres_api_rest_data`) e inicialización automática de `sql/schema.sql`:
   ```powershell
   docker compose up -d --wait
   ```
4. Inicia el servidor REST manual en Python (`http://127.0.0.1:8000`):
   ```powershell
   python main.py
   ```
5. Verifica la API en ejecución mediante `curl` o consulta las capturas de funcionamiento en [`docs/evidencias/`](docs/evidencias/).

## Endpoints de la API REST

| Módulo | Métodos | Ruta | Descripción |
|---|---|---|---|
| Salud | `GET` | `/api/health` | Verifica disponibilidad del servidor HTTP y conexión a PostgreSQL |
| Profesores | `GET`, `POST` | `/api/profesores` | Listar/buscar (`?documento=`, `?codigo=`) y registrar profesor |
| Profesores | `GET`, `PUT`, `DELETE` | `/api/profesores/{id}` | Consultar, actualizar o eliminar profesor |
| Profesores | `GET` | `/api/profesores/{id}/cursos` | Consultar cursos asignados a un profesor |
| Aprendices | `GET`, `POST` | `/api/aprendices` | Listar/buscar (`?documento=`) y registrar aprendiz |
| Aprendices | `GET`, `PUT`, `DELETE` | `/api/aprendices/{id}` | Consultar, actualizar o eliminar aprendiz |
| Aprendices | `GET` | `/api/aprendices/{id}/cursos` | Consultar cursos en los que está inscrito |
| Aprendices | `GET` | `/api/aprendices/{id}/rendimiento` | Informe de rendimiento académico del aprendiz |
| Modalidades | `GET` | `/api/modalidades` | Listar modalidades disponibles |
| Cursos | `GET`, `POST` | `/api/cursos` | Listar/buscar (`?codigo=`, `?modalidad=`, `?profesor=`) y crear curso |
| Cursos | `GET`, `PUT`, `DELETE` | `/api/cursos/{id}` | Consultar, actualizar o eliminar curso |
| Cursos | `GET` | `/api/cursos/{id}/aprendices` | Consultar aprendices inscritos en el curso |
| Cursos | `GET` | `/api/cursos/{id}/informe` | Informe académico consolidado del curso |
| Inscripciones | `GET`, `POST` | `/api/inscripciones` | Listar (`?aprendiz=`, `?curso=`, `?estado=`) e inscribir aprendiz |
| Inscripciones | `GET`, `PATCH`, `DELETE` | `/api/inscripciones/{id}` | Consultar, actualizar estado (`Activa`, `Retirada`, `Finalizada`) o eliminar |
| Inscripciones | `GET` | `/api/inscripciones/{id}/calificaciones` | Consultar notas, promedio (`>= 3` notas) y resultado |
| Calificaciones | `GET`, `POST` | `/api/calificaciones` | Listar (`?inscripcion=`, `?profesor=`) y registrar nota (`0.0` a `5.0`) |
| Calificaciones | `GET`, `PUT`, `PATCH`, `DELETE` | `/api/calificaciones/{id}` | Consultar, modificar o eliminar calificación |

Códigos de respuesta implementados: `200`, `201`, `204`, `400`, `404`, `405`, `409` y `500`.

## Arquitectura del proyecto

| Capa | Ubicación | Responsabilidad |
|---|---|---|
| Esquema SQL | [`sql/schema.sql`](sql/schema.sql) | Tablas normalizadas en 3FN (`personas`, `profesores`, `aprendices`, `modalidades`, `cursos`, `inscripciones`, `calificaciones`), PK, FK, `UNIQUE`, `CHECK` e índices en PostgreSQL 16. |
| Dominio (POO) | `src/domain/` | Entidades encapsuladas (`Persona` abstracta, `Profesor`, `Aprendiz`, `Modalidad`, `Curso`, `Inscripcion`, `Calificacion`) y excepciones de dominio. |
| Repositorios (SOLID) | `src/repositories/` | Contratos segregados (`interfaces.py`), conexión transaccional `psycopg` (`db.py`), implementación SQL (`postgres.py`) y en memoria (`memoria.py`). |
| Servicios | `src/services/gestion_academica.py` | Casos de uso académicos y reglas de evaluación desacoplados por inyección de dependencias. |
| API REST manual | `src/api/` · [`main.py`](main.py) | Enrutador HTTP, serializers JSON, controladores y `ThreadingHTTPServer` con biblioteca estándar (`http.server`, `urllib.parse`, `json`). |
| Evidencias | [`docs/evidencias/`](docs/evidencias/) | Capturas en ejecución de Docker/PostgreSQL, endpoints HTTP, validaciones y persistencia tras reinicio. |

## Ejemplos rápidos de uso (`curl`)

```bash
# 1. Verificar salud del servidor y conexión PostgreSQL
curl http://127.0.0.1:8000/api/health

# 2. Registrar un profesor (datos ficticios)
curl -X POST http://127.0.0.1:8000/api/profesores \
  -H "Content-Type: application/json" \
  -d '{"nombre":"Carlos Mendoza","documento":"900100","edad":39,"profesion":"Ingeniero","codigo":"P-100","especialidad":"PostgreSQL"}'

# 3. Consultar informe consolidado de un curso
curl http://127.0.0.1:8000/api/cursos/1/informe
```

## Documentación del proyecto

| Documento | Contenido |
|---|---|
| [Esquema relacional SQL](sql/schema.sql) | Definición en PostgreSQL 16 de las 7 tablas (`personas`, `profesores`, `aprendices`, `modalidades`, `cursos`, `inscripciones`, `calificaciones`), `UNIQUE`, `CHECK`, `FOREIGN KEY` e índices. |
| [Diagrama MER](docs/evidencias/MER.png) | Modelo Entidad-Relación actualizado con las 7 entidades, claves (`PK`, `FK`, `UK`) y relaciones `1:1` / `1:N`. |
| [Guía de flujo de trabajo](CONTRIBUTING.md) | Flujo de ramas (`<rama>` → `dev` → `qa` → `main`), trabajo individual con `git worktree`, issues, verificación local y Pull Requests. |
| [Convenciones de commits](docs/COMMITS.md) | Formato Conventional Commits, alcances y reglas de autoría del repositorio. |
| [Historial de cambios](CHANGELOG.md) | Seguimiento de requerimientos funcionales/no funcionales y entregas del proyecto. |
| [Sustentación de análisis y diseño de BD](docs/evidencias/sustentacion-diseno-bd.md) | Respuestas en lenguaje sencillo sobre análisis del sistema original, entidades, modelo relacional, diccionario de datos, normalización (1FN–3FN) y justificación tecnológica. |
| [Evidencia: volumen Docker](docs/evidencias/01-docker-volumen-persistencia.png) | Volumen persistente `postgres_api_rest_data` activo en Docker Desktop. |
| [Evidencia: tablas PostgreSQL](docs/evidencias/02-postgresql-tablas.png) | Las 7 tablas creadas y catálogo inicial de `modalidades` en PostgreSQL 16. |
| [Evidencia: salud y modalidades](docs/evidencias/03-api-health-modalidades.png) | Respuesta HTTP `200` de `BaseHTTP/0.6 Python/3.12.10` en `/api/health` y `/api/modalidades`. |
| [Evidencia: profesores y cursos](docs/evidencias/04-api-profesores-cursos.png) | Registro y consulta de profesor (`POST/GET /api/profesores`) y creación/asignación de curso (`POST /api/cursos`, `GET /api/profesores/{id}/cursos`). |
| [Evidencia: aprendices e inscripciones](docs/evidencias/05-api-aprendices-inscripciones.png) | Registro/consulta de aprendiz, inscripción N:M (`POST /api/inscripciones`) y consulta `GET /api/aprendices/{id}/cursos`. |
| [Evidencia: calificaciones, informes y validaciones](docs/evidencias/06-api-calificaciones-informes.png) | Cálculo de promedio/aprobación en `/api/inscripciones/{id}/calificaciones`, informe consolidado `/api/cursos/{id}/informe` y errores HTTP `400`/`409`. |
| [Evidencia: persistencia tras reinicio](docs/evidencias/07-persistencia-reinicio.png) | Consulta `/api/cursos/43/informe` devolviendo datos conservados en `postgres_api_rest_data` tras recrear el contenedor. |
