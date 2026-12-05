# Guía de flujo de trabajo

Para consultar el alcance del proyecto, el modelo de datos en PostgreSQL 16, las reglas de negocio y la arquitectura de la API REST, revisa el [README](README.md).

## Ramas y regla de promoción

| Rama | Propósito | Regla de modificación |
|---|---|---|
| `dev` | Integración de cambios de desarrollo. | Solo mediante Pull Request desde una rama de trabajo (`<tipo>/<nombre>`), salvo autorización expresa del propietario. |
| `qa` | Verificación integral antes de pasar a estable. | **Nunca hacer commits directos.** Solo recibe cambios mediante Pull Request desde `dev`. |
| `main` | Estado estable aprobado de cada entrega. | **Nunca hacer commits directos.** Solo recibe cambios mediante Pull Request desde `qa`. |

### Flujo obligatorio por cada cambio (3 Pull Requests)

Todo cambio lógico (documentación, SQL, dominio, repositorios, API, pruebas o evidencias) sigue estrictamente este ciclo, tomado como referencia de `Santiagopro23YT/api-django`:

1. **Crear rama de trabajo desde `origin/dev`:**
   - Crea una rama descriptiva según el tipo de cambio (`docs/...`, `feat/...`, `fix/...`, `refactor/...`, `build/...`, `test/...`).
   - Realiza los commits siguiendo [Convenciones de commits](docs/COMMITS.md) y publica esa rama en `origin`.
2. **Integrar en `dev` (PR #1: `<rama-trabajo>` → `dev`):**
   - Abre un Pull Request hacia `dev`, revisa que el diff corresponda al alcance y haz merge.
3. **Promover a `qa` (PR #2: `dev` → `qa`):**
   - Abre un Pull Request de `dev` hacia `qa` y haz merge.
   - En `qa`, verifica el levantamiento de PostgreSQL 16, la aplicación de `sql/schema.sql`, las pruebas (`python -m unittest`), los endpoints HTTP/JSON, `GET /api/health` y las capturas en [docs/evidencias/](docs/evidencias/).
   - Si aparece algún fallo en `qa`, corrígelo en una rama nueva desde `dev` y repite la promoción `dev` → `qa`.
4. **Promover a `main` (PR #3: `qa` → `main`):**
   - Una vez validado `qa`, abre un Pull Request de `qa` hacia `main` y haz merge para publicar la entrega estable.
5. **Limpiar la rama de trabajo:**
   - Elimina la rama temporal local/remota y la copia aislada (`git worktree`) una vez integrada.

## Trabajo en copias aisladas

Trabaja siempre en copias aisladas desde `origin/dev` para mantener limpio el árbol principal:

1. **Código:** crea cada rama de trabajo desde `dev` con `git worktree` y elimínala al cerrar el ciclo:

   ```bash
   git worktree add ../api-rest-<rama> -b <tipo>/<rama> origin/dev
   git worktree remove ../api-rest-<rama>
   ```

2. **Datos:** usa solo datos ficticios en ejemplos, pruebas y capturas de [docs/evidencias/](docs/evidencias/). Nunca subas `.env` ni credenciales reales de PostgreSQL.

## Issues

- Usa un título específico e indica el módulo o capa afectada (`domain`, `repositories`, `services`, `api`, `sql`, `profesores`, `aprendices`, `cursos`, `inscripciones`, `calificaciones`, `rendimiento`, `tests` o `docs`).
- Para un error, describe los pasos para reproducirlo, el código HTTP (`200`, `201`, `400`, `404`, `409`, `500`) o mensaje obtenido y el resultado esperado.
- Para una mejora, explica la necesidad, el alcance respecto a la fase y el resultado esperado.
- Usa datos ficticios; nunca expongas credenciales reales ni archivos `.env`.

## Verificación local antes de abrir un Pull Request

1. Verifica que estés sobre tu rama de trabajo creada desde `origin/dev` (nunca sobre `main`, `qa` ni directamente sobre `dev`).
2. Verifica que se use Python 3.12+ sin frameworks automáticos de API REST (biblioteca estándar para HTTP/JSON y `psycopg` para conectar con PostgreSQL 16).
3. Comprueba que PostgreSQL 16 esté activo (`docker compose ps` o servicio local) y que `sql/schema.sql` aplique tablas, claves y restricciones (`UNIQUE`, `CHECK`, `FOREIGN KEY`) sin errores.
4. Ejecuta la suite de pruebas (`python -m unittest discover -s tests -v`) y verifica que todas pasen.
5. Confirma que la API responda en `GET /api/health` y en los endpoints activos con JSON válido y códigos HTTP correctos, guardando las capturas en `docs/evidencias/`.
6. Revisa `git status` para excluir `.env`, `venv/`, `__pycache__/`, `*.pyc`, `*.db`, `*.sqlite3` y temporales del IDE.

## Pull Requests

- Usa exactamente dos secciones en la descripción: **Objetivo**, con una frase sobre qué se integra y en qué rama destino, y **Cambios incorporados**, con un punto breve por cambio. No incluyas listas de verificaciones ni pendientes. Referencia el Issue si existe.
- Estructura de ejemplo por etapa:
  - `<rama-trabajo> -> dev`: *"Integrar en `dev` ..."*
  - `dev -> qa`: *"Promover de `dev` a `qa` ..."*
  - `qa -> main`: *"Promover de `qa` a `main` ..."*
- Comprueba que los archivos incluidos correspondan al alcance y que la rama base (`dev`, `qa` o `main`) sea la correcta.
