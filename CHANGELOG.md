# Historial de cambios

Registro de avances del repositorio `api-rest`, agrupados por la integración (Pull Requests `<rama>` → `dev` → `qa` → `main`) que promueve cada entregable desde el proyecto base [`sistema-gestion-academica`](https://github.com/Santiagopro23YT/sistema-gestion-academica) hacia PostgreSQL 16 y una API REST manual en Python.

## Cobertura de requerimientos del proyecto

| Requerimiento | Descripción | Estado |
|---|---|---|
| **RF1** | Gestión de profesores (registrar, consultar, listar, buscar) | Pendiente de implementación |
| **RF2** | Gestión de aprendices (registrar, consultar, listar, buscar) | Pendiente de implementación |
| **RF3** | Gestión de cursos, modalidades y profesor responsable | Pendiente de implementación |
| **RF4** | Gestión de inscripciones (relación N:M, estados y unicidad) | Pendiente de implementación |
| **RF5** | Registro, modificación y consulta de calificaciones (`0.0` a `5.0`) | Pendiente de implementación |
| **RF6** | Rendimiento académico (mínimo 3 notas, promedio, aprobación ≥ `3.0` e informes) | Pendiente de implementación |
| **RNF1** | Diseño relacional en PostgreSQL 16 (7 entidades mínimas, `1:1`, `1:N`, `N:M`, 1FN–3FN) | Implementado en `sql/schema.sql` |
| **RNF2** | Aplicación de los 4 pilares de POO y 5 principios SOLID | Planificado |
| **RNF3** | Persistencia permanente en PostgreSQL 16 (Docker Compose o instancia local) | Implementado (`docker-compose.yml`) |
| **RNF4** | API REST manual en Python (`http.server` + `json` + `psycopg`, sin frameworks automáticos) | Planificado |
| **RNF5** | Pruebas automatizadas (`unittest`) y evidencias en `docs/evidencias/` | En progreso (pruebas DDL/CRUD BD) |
| **RNF6** | Control de versiones Git/GitHub (`<rama>` → `dev` → `qa` → `main`), Conventional Commits y guías del proyecto | Configurado |

## [0.2.0] — Entorno PostgreSQL 16, esquema relacional y pruebas CRUD

### Base de datos relacional y pruebas (`build/postgres-y-esquema`)
- Configuración de PostgreSQL 16 con volumen persistente (`postgres_api_rest_data`) en `docker-compose.yml`, `.env.example` y `requirements.txt` (`psycopg[binary]`, `python-dotenv`).
- Implementación de `sql/schema.sql` con las 7 tablas normalizadas en 3FN (`personas`, `profesores`, `aprendices`, `modalidades`, `cursos`, `inscripciones`, `calificaciones`), relaciones `1:1`, `1:N` y `N:M`, restricciones `UNIQUE`/`CHECK`/`ON DELETE RESTRICT`/`CASCADE`, índices y catálogo inicial de `modalidades`.
- Pruebas automatizadas en `tests/test_database_schema.py` (CRUD completo y validación de restricciones `UniqueViolation`, `CheckViolation`, `ForeignKeyViolation`) y evidencias visuales en `docs/evidencias/`.

## [0.1.0] — Base del repositorio y flujo de trabajo

### Documentación inicial ([#1](https://github.com/Santiagopro23YT/api-rest/pull/1), [#2](https://github.com/Santiagopro23YT/api-rest/pull/2), [#3](https://github.com/Santiagopro23YT/api-rest/pull/3))
- [`7ea4f41`](https://github.com/Santiagopro23YT/api-rest/commit/7ea4f41) docs: adaptar documentacion inicial y flujo de trabajo — **RNF6**
