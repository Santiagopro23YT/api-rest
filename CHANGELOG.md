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
| **RNF1** | Diseño relacional en PostgreSQL 16 (7 entidades mínimas, `1:1`, `1:N`, `N:M`, 1FN–3FN) | Planificado |
| **RNF2** | Aplicación de los 4 pilares de POO y 5 principios SOLID | Planificado |
| **RNF3** | Persistencia permanente en PostgreSQL 16 (Docker Compose o instancia local) | Planificado |
| **RNF4** | API REST manual en Python (`http.server` + `json` + `psycopg`, sin frameworks automáticos) | Planificado |
| **RNF5** | Pruebas automatizadas (`unittest`) y evidencias en `docs/evidencias/` | Planificado |
| **RNF6** | Control de versiones Git/GitHub (`<rama>` → `dev` → `qa` → `main`), Conventional Commits y guías del proyecto | Configurado |

## [0.1.0] — Base del repositorio y flujo de trabajo

### Documentación inicial
- Adaptación de `README.md`, `CONTRIBUTING.md`, `docs/COMMITS.md`, `CHANGELOG.md` y `.gitignore` al alcance de `api-rest`, PostgreSQL 16, Python sin frameworks automáticos y flujo estricto de 3 Pull Requests (`<rama>` → `dev` → `qa` → `main`).
