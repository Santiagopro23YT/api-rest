# Guía de flujo de trabajo

Para arquitectura, instalación y endpoints del proyecto, consulta el [README](README.md).

## Ramas y flujo obligatorio (3 Pull Requests)

| Rama | Propósito | Regla |
|---|---|---|
| `dev` | Integración de cambios. | Solo mediante PR desde rama `<tipo>/<nombre>` creada desde `origin/dev`. |
| `qa` | Validación previa a producción. | **Sin commits directos.** Solo PR desde `dev`. |
| `main` | Versión estable aprobada. | **Sin commits directos.** Solo PR desde `qa`. |

1. Crea una copia aislada desde `origin/dev` (`git worktree add ../api-rest-<rama> -b <tipo>/<rama> origin/dev`) y haz commits según [COMMITS.md](docs/COMMITS.md).
2. Abre PR #1 (`<rama>` → `dev`) y fusiona eliminando la rama de trabajo.
3. Abre PR #2 (`dev` → `qa`), valida PostgreSQL 16, `sql/schema.sql`, endpoints de `python main.py` y evidencias en [docs/evidencias/](docs/evidencias/), y fusiona.
4. Abre PR #3 (`qa` → `main`), fusiona y elimina el worktree (`git worktree remove ../api-rest-<rama>`).

## Verificación local y Pull Requests

- Verifica Python 3.12+ sin frameworks REST automáticos, PostgreSQL 16 activo, `sql/schema.sql` aplicado y `GET /api/health` respondiendo correctamente.
- Usa solo datos ficticios en ejemplos o capturas y excluye `.env`, `venv/`, `__pycache__/`, `*.pyc`, `*.db` y `*.sqlite3` de `git status`.
- En **Issues** indica módulo afectado, pasos, resultado esperado y código HTTP.
- En **Pull Requests** usa únicamente dos secciones: **Objetivo** (frase con alcance y rama destino) y **Cambios incorporados** (puntos breves), sin listas de pendientes ni verificaciones.
