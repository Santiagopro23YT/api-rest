# Convenciones de commits

El proyecto usa Conventional Commits con un tipo en inglés y una descripción en español, en minúsculas y con un verbo en infinitivo.

```text
tipo(alcance): descripción breve
tipo: descripción breve
```

El alcance es opcional. Úsalo cuando identifique con claridad el módulo o la capa afectada (`docs`, `sql`, `domain`, `repositories`, `services`, `api`, `http`, `profesores`, `aprendices`, `cursos`, `inscripciones`, `calificaciones`, `rendimiento`, `tests`, `docker`, `config`).
Procura que el encabezado tenga hasta 72 caracteres y evita cerrarlo con un punto.

| Tipo | Uso |
|---|---|
| `feat` | Incorporar una funcionalidad o endpoint. |
| `fix` | Corregir un error. |
| `docs` | Crear o actualizar documentación (análisis, MER, modelo relacional, diccionario, evidencias). |
| `refactor` | Reorganizar el código preservando su comportamiento (POO / SOLID). |
| `test` | Añadir o modificar pruebas unitarias o de integración (`unittest`). |
| `build` | Configurar dependencias, `docker-compose.yml`, `.env.example` o entorno. |
| `chore` | Realizar tareas de mantenimiento general. |

## Descripción

Haz un commit por cambio lógico. Si el título es insuficiente, deja una línea en blanco y añade un cuerpo breve con dos a cinco puntos que expliquen qué cambió y qué módulos o capas se vieron afectados. Menciona verificaciones solo cuando se hayan ejecutado. Para un cambio incompatible, usa `!` después del tipo o alcance, o el pie `BREAKING CHANGE:`.

Ejemplo de commit del proyecto:

```text
docs(base): definir alcance de api-rest y flujo de tres pull requests

- adaptar readme, contributing, changelog y commits al proyecto postgresql 16
- documentar reglas de ramas, copias aisladas y autoria del propietario
```

## Autoría y publicación

- Usa exclusivamente la cuenta de GitHub del propietario, **@Santiagopro23YT**, y la identidad Git verificada (`Santiagopro23YT <89999870+Santiagopro23YT@users.noreply.github.com>`).
- Queda prohibido añadir asistentes o bots como coautores o contribuidores, incluidas líneas `Co-authored-by` automáticas.
- **Prohibido hacer commits directos en `main` o `qa`:** todo cambio debe nacer en una rama desde `origin/dev` y avanzar mediante Pull Requests (`<rama>` → `dev` → `qa` → `main`).
- Antes de publicar, verifica:
  1. Rama actual (`git branch --show-current`) distinta de `main` y `qa`.
  2. Identidad efectiva (`git config user.name` y `git config user.email`) y sesión activa (`gh auth status`).
  3. Cambios preparados (`git diff --staged`) libres de `.env`, `venv/`, `__pycache__/`, `*.pyc`, `*.db`, `*.sqlite3` y temporales del IDE.
- Evita `--force` y confirma que el remoto apunta al Pull Request integrado. Consulta el [flujo de ramas y Pull Requests](../CONTRIBUTING.md).
