# Historial de cambios

Registro de avances del repositorio `api-rest`, agrupados por la integración (Pull Requests `<rama>` → `dev` → `qa` → `main`) que promueve cada entregable desde el proyecto base [`sistema-gestion-academica`](https://github.com/Santiagopro23YT/sistema-gestion-academica) hacia PostgreSQL 16 y una API REST manual en Python.

## Cobertura de requerimientos del proyecto

| Requerimiento | Descripción | Estado |
|---|---|---|
| **RF1** | Gestión de profesores (registrar, consultar, listar, buscar) | Implementado (dominio, BD y API REST) |
| **RF2** | Gestión de aprendices (registrar, consultar, listar, buscar) | Implementado (dominio, BD y API REST) |
| **RF3** | Gestión de cursos, modalidades y profesor responsable | Implementado (dominio, BD y API REST) |
| **RF4** | Gestión de inscripciones (relación N:M, estados y unicidad) | Implementado (dominio, BD y API REST) |
| **RF5** | Registro, modificación y consulta de calificaciones (`0.0` a `5.0`) | Implementado (dominio, BD y API REST) |
| **RF6** | Rendimiento académico (mínimo 3 notas, promedio, aprobación ≥ `3.0` e informes) | Implementado (dominio, BD y API REST) |
| **RNF1** | Diseño relacional en PostgreSQL 16 (7 entidades mínimas, `1:1`, `1:N`, `N:M`, 1FN–3FN) | Implementado en `sql/schema.sql` |
| **RNF2** | Aplicación de los 4 pilares de POO y 5 principios SOLID | Implementado en `src/` |
| **RNF3** | Persistencia permanente en PostgreSQL 16 (Docker Compose o instancia local) | Implementado (`docker-compose.yml`, `psycopg`) |
| **RNF4** | API REST manual en Python (`http.server` + `json` + `psycopg`, sin frameworks automáticos) | Implementado en `src/api/` y `main.py` |
| **RNF5** | Pruebas automatizadas (`unittest`) y evidencias en `docs/evidencias/` | Completado (`10/10` pruebas y 6 capturas) |
| **RNF6** | Control de versiones Git/GitHub (`<rama>` → `dev` → `qa` → `main`), Conventional Commits y guías del proyecto | Configurado |

## [1.0.0] — API REST manual en Python + PostgreSQL 16

### Capa HTTP REST manual y pruebas integrales (`feat/api-rest-manual`)
- Implementación de `src/api/router.py`, `src/api/serializers.py`, `src/api/handlers.py`, `src/api/server.py` y `main.py` con biblioteca estándar (`http.server`, `urllib.parse`, `json`), sin frameworks automáticos de API REST.
- Exposición completa de endpoints para `/api/health`, profesores, aprendices, modalidades, cursos, inscripciones, calificaciones e informes académicos con códigos `200`, `201`, `204`, `400`, `404`, `405`, `409` y `500`.
- Pruebas de integración HTTP sobre PostgreSQL 16 en `tests/test_api_endpoints.py` (`10/10` pruebas aprobadas) y evidencias en `docs/evidencias/05-pruebas-api-endpoints.png` y `docs/evidencias/06-api-rest-ejecucion.png`.

## [0.3.0] — Migración de dominio POO/SOLID, repositorios PostgreSQL y servicios

### Dominio, repositorios y servicios ([#10](https://github.com/Santiagopro23YT/api-rest/pull/10), [#11](https://github.com/Santiagopro23YT/api-rest/pull/11), [#12](https://github.com/Santiagopro23YT/api-rest/pull/12))
- [`592378a`](https://github.com/Santiagopro23YT/api-rest/commit/592378a) feat(domain): migrar dominio poo/solid y repositorios postgresql — **RF1–RF6, RNF2, RNF3, RNF5**

## [0.2.0] — Entorno PostgreSQL 16, esquema relacional y pruebas CRUD

### Base de datos relacional y pruebas ([#4](https://github.com/Santiagopro23YT/api-rest/pull/4), [#5](https://github.com/Santiagopro23YT/api-rest/pull/5), [#6](https://github.com/Santiagopro23YT/api-rest/pull/6))
- [`ee4f6ed`](https://github.com/Santiagopro23YT/api-rest/commit/ee4f6ed) build(sql): configurar postgresql 16, esquema relacional y pruebas crud — **RNF1, RNF3, RNF5**
- [`539a924`](https://github.com/Santiagopro23YT/api-rest/commit/539a924) docs(evidencias): actualizar capturas en terminal a pantalla completa ([#7](https://github.com/Santiagopro23YT/api-rest/pull/7), [#8](https://github.com/Santiagopro23YT/api-rest/pull/8), [#9](https://github.com/Santiagopro23YT/api-rest/pull/9)) — **RNF5**

## [0.1.0] — Base del repositorio y flujo de trabajo

### Documentación inicial ([#1](https://github.com/Santiagopro23YT/api-rest/pull/1), [#2](https://github.com/Santiagopro23YT/api-rest/pull/2), [#3](https://github.com/Santiagopro23YT/api-rest/pull/3))
- [`7ea4f41`](https://github.com/Santiagopro23YT/api-rest/commit/7ea4f41) docs: adaptar documentacion inicial y flujo de trabajo — **RNF6**
