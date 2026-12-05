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
| **RNF1** | Diseño relacional en PostgreSQL 16 (7 entidades mínimas, `1:1`, `1:N`, `N:M`, 1FN–3FN) | Implementado en `sql/schema.sql` y sustentado en `docs/evidencias/` |
| **RNF2** | Aplicación de los 4 pilares de POO y 5 principios SOLID | Implementado en `src/` |
| **RNF3** | Persistencia permanente en PostgreSQL 16 (Docker Compose o instancia local) | Implementado (`docker-compose.yml`, `psycopg`) |
| **RNF4** | API REST manual en Python (`http.server` + `json` + `psycopg`, sin frameworks automáticos) | Implementado en `src/api/` y `main.py` |
| **RNF5** | Evidencias visuales de ejecución y validación en `docs/evidencias/` | Completado (7 capturas en pantalla completa) |
| **RNF6** | Control de versiones Git/GitHub (`<rama>` → `dev` → `qa` → `main`), Conventional Commits y guías del proyecto | Configurado |

## [1.0.5] — Simplificación y renombre del documento de sustentaciones

### Simplificación de `docs/evidencias/sustentaciones.md` (`docs/simplificar-sustentaciones`)
- Renombre de `docs/evidencias/sustentacion-diseno-bd.md` a `docs/evidencias/sustentaciones.md`.
- Simplificación de todo el contenido en cinco secciones claras y concisas de un único párrafo cada una.
- Actualización de `README.md` y `CHANGELOG.md` con la nueva ruta del documento.

## [1.0.4] — Incorporación del diagrama MER en `docs/evidencias/`

### Diagrama MER ([#25](https://github.com/Santiagopro23YT/api-rest/pull/25), [#26](https://github.com/Santiagopro23YT/api-rest/pull/26), [#27](https://github.com/Santiagopro23YT/api-rest/pull/27))
- [`aee03f1`](https://github.com/Santiagopro23YT/api-rest/commit/aee03f1) docs(evidencias): agregar diagrama mer en evidencias
- Incorporación de `docs/evidencias/MER.png` alineado con las 7 tablas, claves (`PK`, `FK`, `UK`) y cardinalidades (`1:1`, `1:N`) definidas en `sql/schema.sql`.
- Actualización de `README.md` y `CHANGELOG.md` para referenciar el diagrama en la documentación del proyecto.

## [1.0.3] — Sustentación documental de análisis y diseño de base de datos

### Documento de sustentación en `docs/evidencias/` ([#22](https://github.com/Santiagopro23YT/api-rest/pull/22), [#23](https://github.com/Santiagopro23YT/api-rest/pull/23), [#24](https://github.com/Santiagopro23YT/api-rest/pull/24))
- [`948c75a`](https://github.com/Santiagopro23YT/api-rest/commit/948c75a) docs(evidencias): agregar sustentacion de diseno bd y analisis — **RNF1**
- Creación de `docs/evidencias/sustentacion-diseno-bd.md` en lenguaje sencillo con el análisis del sistema de consola, definición de las 7 entidades y relaciones (`1:1`, `1:N`, `N:M`), modelo relacional y diccionario de datos completo, normalización (1FN–3FN) y justificación técnica (PostgreSQL 16, POO, SOLID y API REST manual).
- Actualización de `README.md` y `CHANGELOG.md` para enlazar el documento de sustentación.

## [1.0.2] — Sustitución de carpeta `tests` por evidencias en ejecución

### Evidencias en ejecución ([#19](https://github.com/Santiagopro23YT/api-rest/pull/19), [#20](https://github.com/Santiagopro23YT/api-rest/pull/20), [#21](https://github.com/Santiagopro23YT/api-rest/pull/21))
- [`011fac7`](https://github.com/Santiagopro23YT/api-rest/commit/011fac7) docs(evidencias): reemplazar pruebas por capturas en ejecucion — **RNF5**
- Eliminación de la carpeta `tests/` y de las capturas anteriores de `unittest`.
- Incorporación de capturas en ejecución real de la API REST sobre PostgreSQL 16 en `docs/evidencias/` (`03-api-health-modalidades.png`, `04-api-profesores-cursos.png`, `05-api-aprendices-inscripciones.png`, `06-api-calificaciones-informes.png`).
- Actualización de `README.md`, `CONTRIBUTING.md`, `docs/COMMITS.md` y `CHANGELOG.md` para reflejar la verificación por evidencias en ejecución.

## [1.0.1] — Consolidación documental y evidencia de persistencia

### Documentación final y verificación de volumen ([#16](https://github.com/Santiagopro23YT/api-rest/pull/16), [#17](https://github.com/Santiagopro23YT/api-rest/pull/17), [#18](https://github.com/Santiagopro23YT/api-rest/pull/18))
- [`28758ba`](https://github.com/Santiagopro23YT/api-rest/commit/28758ba) docs(cierre): documentar arquitectura, ejemplos y evidencia de persistencia — **RNF5**

## [1.0.0] — API REST manual en Python + PostgreSQL 16

### Capa HTTP REST manual y pruebas integrales ([#13](https://github.com/Santiagopro23YT/api-rest/pull/13), [#14](https://github.com/Santiagopro23YT/api-rest/pull/14), [#15](https://github.com/Santiagopro23YT/api-rest/pull/15))
- [`3792421`](https://github.com/Santiagopro23YT/api-rest/commit/3792421) feat(api): implementar servidor http manual y endpoints rest — **RF1–RF6, RNF2, RNF4, RNF5**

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
