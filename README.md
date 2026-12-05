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
| **Fase 2: BD relacional y capa de datos** | Script DDL SQL para PostgreSQL, creación de tablas y restricciones, pruebas CRUD en BD y repositorios persistentes en Python reemplazando `RepositorioMemoria`. | Planificado |
| **Fase 3: API REST manual y pruebas** | Servidor HTTP/JSON en Python estándar, endpoints REST, códigos HTTP (`200`, `201`, `400`, `404`, `409`, `500`), pruebas automatizadas (`unittest`) y evidencias. | Planificado |

## Tecnologías y restricciones técnicas

- **Lenguaje:** Python 3.12+ (programación orientada a objetos y principios SOLID).
- **Base de datos relacional:** **PostgreSQL 16** (con driver `psycopg` y despliegue mediante Docker Compose o instancia local), elegida por su robustez transaccional ACID, integridad referencial estricta (`1:1`, `1:N` y `N:M`), restricciones `CHECK`/`UNIQUE` y precisión decimal exacta (`NUMERIC(3, 2)`).
- **API REST:** Implementación manual con biblioteca estándar de Python (`http.server`, `urllib.parse`, `json`), sin frameworks que automaticen rutas, serialización o CRUD.
- **Control de versiones:** Git y GitHub con flujo por ramas (`dev`, `qa`, `main`) y desarrollo individual por `@Santiagopro23YT`.

## Documentación del proyecto

| Documento | Contenido |
|---|---|
| [Guía de flujo de trabajo](CONTRIBUTING.md) | Flujo de ramas (`<rama>` → `dev` → `qa` → `main`), trabajo individual con `git worktree`, issues, verificación local y Pull Requests. |
| [Convenciones de commits](docs/COMMITS.md) | Formato Conventional Commits, alcances y reglas de autoría del repositorio. |
| [Historial de cambios](CHANGELOG.md) | Seguimiento de requerimientos funcionales/no funcionales y entregas del proyecto. |
| [Evidencias de ejecución](docs/evidencias/) | Capturas de pruebas de base de datos, persistencia, endpoints y respuestas JSON. |
