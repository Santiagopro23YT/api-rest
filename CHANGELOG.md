# Historial de cambios

Avances de `api-rest` promovidos mediante Pull Requests (`<rama>` → `dev` → `qa` → `main`) desde [`sistema-gestion-academica`](https://github.com/Santiagopro23YT/sistema-gestion-academica).

## Cobertura de requerimientos

| Código | Requerimiento | Estado |
|---|---|---|
| **RF1–RF6** | Gestión de profesores, aprendices, cursos, inscripciones N:M, calificaciones (`0.0`–`5.0`) e informes de rendimiento (mínimo 3 notas, aprobación ≥ `3.0`). | Implementado (dominio, PostgreSQL y API REST) |
| **RNF1–RNF4** | Esquema PostgreSQL 16 (7 tablas, `1:1`, `1:N`, `N:M`, 1FN–3FN), POO (4 pilares), SOLID (5 principios), persistencia Docker y API REST manual (`http.server` + `json` + `psycopg`). | Implementado en `sql/`, `src/` y `main.py` |
| **RNF5–RNF6** | Diagrama MER, sustentaciones, 7 capturas de ejecución en `docs/evidencias/` y flujo Git/GitHub. | Completado y documentado |

## Versiones

- **[1.0.6]** `docs(documentacion): simplificar documentacion general` (`docs/simplificar-documentacion`) — Simplificación de `README.md`, `CONTRIBUTING.md`, `docs/COMMITS.md` y `CHANGELOG.md`.
- **[1.0.5]** [`2ea3150`](https://github.com/Santiagopro23YT/api-rest/commit/2ea3150) ([#28](https://github.com/Santiagopro23YT/api-rest/pull/28), [#29](https://github.com/Santiagopro23YT/api-rest/pull/29), [#30](https://github.com/Santiagopro23YT/api-rest/pull/30)) — Renombre y simplificación a `docs/evidencias/sustentaciones.md`.
- **[1.0.4]** [`aee03f1`](https://github.com/Santiagopro23YT/api-rest/commit/aee03f1) ([#25](https://github.com/Santiagopro23YT/api-rest/pull/25), [#26](https://github.com/Santiagopro23YT/api-rest/pull/26), [#27](https://github.com/Santiagopro23YT/api-rest/pull/27)) — Incorporación de `docs/evidencias/MER.png` alineado con `sql/schema.sql`.
- **[1.0.3]** [`948c75a`](https://github.com/Santiagopro23YT/api-rest/commit/948c75a) ([#22](https://github.com/Santiagopro23YT/api-rest/pull/22), [#23](https://github.com/Santiagopro23YT/api-rest/pull/23), [#24](https://github.com/Santiagopro23YT/api-rest/pull/24)) — Documento inicial de sustentación en `docs/evidencias/`.
- **[1.0.2]** [`011fac7`](https://github.com/Santiagopro23YT/api-rest/commit/011fac7) ([#19](https://github.com/Santiagopro23YT/api-rest/pull/19), [#20](https://github.com/Santiagopro23YT/api-rest/pull/20), [#21](https://github.com/Santiagopro23YT/api-rest/pull/21)) — Sustitución de `tests/` por capturas en ejecución real de la API sobre PostgreSQL 16 (`03`–`06`).
- **[1.0.1]** [`28758ba`](https://github.com/Santiagopro23YT/api-rest/commit/28758ba) ([#16](https://github.com/Santiagopro23YT/api-rest/pull/16), [#17](https://github.com/Santiagopro23YT/api-rest/pull/17), [#18](https://github.com/Santiagopro23YT/api-rest/pull/18)) — Consolidación documental y evidencia de persistencia tras reinicio (`07`).
- **[1.0.0]** [`3792421`](https://github.com/Santiagopro23YT/api-rest/commit/3792421) ([#13](https://github.com/Santiagopro23YT/api-rest/pull/13), [#14](https://github.com/Santiagopro23YT/api-rest/pull/14), [#15](https://github.com/Santiagopro23YT/api-rest/pull/15)) — Implementación del servidor HTTP REST manual y endpoints.
- **[0.3.0]** [`592378a`](https://github.com/Santiagopro23YT/api-rest/commit/592378a) ([#10](https://github.com/Santiagopro23YT/api-rest/pull/10), [#11](https://github.com/Santiagopro23YT/api-rest/pull/11), [#12](https://github.com/Santiagopro23YT/api-rest/pull/12)) — Migración de dominio POO/SOLID, repositorios PostgreSQL y servicios.
- **[0.2.0]** [`ee4f6ed`](https://github.com/Santiagopro23YT/api-rest/commit/ee4f6ed) · [`539a924`](https://github.com/Santiagopro23YT/api-rest/commit/539a924) ([#4](https://github.com/Santiagopro23YT/api-rest/pull/4)–[#9](https://github.com/Santiagopro23YT/api-rest/pull/9)) — PostgreSQL 16, `sql/schema.sql` y capturas iniciales (`01`, `02`).
- **[0.1.0]** [`7ea4f41`](https://github.com/Santiagopro23YT/api-rest/commit/7ea4f41) ([#1](https://github.com/Santiagopro23YT/api-rest/pull/1), [#2](https://github.com/Santiagopro23YT/api-rest/pull/2), [#3](https://github.com/Santiagopro23YT/api-rest/pull/3)) — Base documental y flujo de trabajo inicial.
