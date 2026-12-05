# Historial de cambios

Registro de avances del repositorio `api-rest`, agrupados por la integración (Pull Requests `<rama>` → `dev` → `qa` → `main`) que promueve cada entregable desde el proyecto base [`sistema-gestion-academica`](https://github.com/Santiagopro23YT/sistema-gestion-academica) hacia PostgreSQL 16 y una API REST manual en Python.

## Cobertura de requerimientos del proyecto

| Requerimiento | Descripción | Estado |
|---|---|---|
| **RF1** | Gestión de profesores (registrar, consultar, listar, buscar) | Implementado en dominio/servicios (Fase 2) |
| **RF2** | Gestión de aprendices (registrar, consultar, listar, buscar) | Implementado en dominio/servicios (Fase 2) |
| **RF3** | Gestión de cursos, modalidades y profesor responsable | Implementado en dominio/servicios (Fase 2) |
| **RF4** | Gestión de inscripciones (relación N:M, estados y unicidad) | Implementado en dominio/servicios (Fase 2) |
| **RF5** | Registro, modificación y consulta de calificaciones (`0.0` a `5.0`) | Implementado en dominio/servicios (Fase 2) |
| **RF6** | Rendimiento académico (mínimo 3 notas, promedio, aprobación ≥ `3.0` e informes) | Implementado en dominio/servicios (Fase 2) |
| **RNF1** | Diseño relacional en PostgreSQL 16 (7 entidades mínimas, `1:1`, `1:N`, `N:M`, 1FN–3FN) | Implementado en `sql/schema.sql` |
| **RNF2** | Aplicación de los 4 pilares de POO y 5 principios SOLID | Implementado en `src/domain/`, `src/repositories/`, `src/services/` |
| **RNF3** | Persistencia permanente en PostgreSQL 16 (Docker Compose o instancia local) | Implementado (`docker-compose.yml`, `psycopg`) |
| **RNF4** | API REST manual en Python (`http.server` + `json` + `psycopg`, sin frameworks automáticos) | Planificado (Fase 3) |
| **RNF5** | Pruebas automatizadas (`unittest`) y evidencias en `docs/evidencias/` | En progreso (`7/7` pruebas Fase 2) |
| **RNF6** | Control de versiones Git/GitHub (`<rama>` → `dev` → `qa` → `main`), Conventional Commits y guías del proyecto | Configurado |

## [0.3.0] — Migración de dominio POO/SOLID, repositorios PostgreSQL y servicios

### Dominio, repositorios y servicios (`feat/dominio-y-repositorios`)
- Migración de `Persona` (abstracta), `Profesor`, `Aprendiz`, `Modalidad`, `Curso`, `Inscripcion` y `Calificacion` en `src/domain/` aplicando los 4 pilares de POO y validaciones de negocio.
- Implementación de contratos segregados (`src/repositories/interfaces.py`), repositorios PostgreSQL con `psycopg` (`src/repositories/postgres.py`) y equivalentes en memoria (`src/repositories/memoria.py`) respetando LSP y DIP.
- Implementación de `GestionAcademica` en `src/services/gestion_academica.py` con gestión de estados de inscripción, reglas de evaluación (`>= 3` notas, aprobación `>= 3.0`) e informes académicos.
- Pruebas unitarias y de persistencia real en `tests/test_domain_and_services.py` y `tests/test_postgres_repositories.py` (`7/7` aprobadas) con captura en `docs/evidencias/04-pruebas-dominio-y-servicios.png`.

## [0.2.0] — Entorno PostgreSQL 16, esquema relacional y pruebas CRUD

### Base de datos relacional y pruebas ([#4](https://github.com/Santiagopro23YT/api-rest/pull/4), [#5](https://github.com/Santiagopro23YT/api-rest/pull/5), [#6](https://github.com/Santiagopro23YT/api-rest/pull/6))
- [`ee4f6ed`](https://github.com/Santiagopro23YT/api-rest/commit/ee4f6ed) build(sql): configurar postgresql 16, esquema relacional y pruebas crud — **RNF1, RNF3, RNF5**
- [`539a924`](https://github.com/Santiagopro23YT/api-rest/commit/539a924) docs(evidencias): actualizar capturas en terminal a pantalla completa ([#7](https://github.com/Santiagopro23YT/api-rest/pull/7), [#8](https://github.com/Santiagopro23YT/api-rest/pull/8), [#9](https://github.com/Santiagopro23YT/api-rest/pull/9)) — **RNF5**

## [0.1.0] — Base del repositorio y flujo de trabajo

### Documentación inicial ([#1](https://github.com/Santiagopro23YT/api-rest/pull/1), [#2](https://github.com/Santiagopro23YT/api-rest/pull/2), [#3](https://github.com/Santiagopro23YT/api-rest/pull/3))
- [`7ea4f41`](https://github.com/Santiagopro23YT/api-rest/commit/7ea4f41) docs: adaptar documentacion inicial y flujo de trabajo — **RNF6**
