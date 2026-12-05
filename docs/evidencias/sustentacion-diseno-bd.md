# Sustentación de Análisis, Diseño de Base de Datos y Migración

Este documento responde de forma clara y sencilla a todas las preguntas del taller de migración desde el aplicativo de consola [`sistema-gestion-academica`](https://github.com/Santiagopro23YT/sistema-gestion-academica) hacia una base de datos relacional en **PostgreSQL 16** y una **API REST manual en Python** en [`api-rest`](https://github.com/Santiagopro23YT/api-rest).

---

## 1. ¿Cómo funcionaba el sistema inicial y por qué había que migrarlo?

El sistema original (`sistema-gestion-academica`) era un programa de consola en Python. Aunque ya estaba bien organizado con clases orientadas a objetos, tenía varias limitaciones prácticas:

- **Clases que tenía:**
  - `Persona` (clase abstracta): guardaba `nombre`, `documento` y `edad`, y definía las acciones comunes `obtener_rol()` y `mostrar_informacion()`.
  - `Profesor` (heredaba de `Persona`): agregaba `profesion`, `codigo` y `especialidad`.
  - `Aprendiz` (heredaba de `Persona`): agregaba `contacto`.
  - `Curso`: guardaba `codigo`, `nombre`, `descripcion`, `duracion_horas`, `modalidad` y una referencia directa al objeto `Profesor`.
  - `Inscripcion`: unía un `Aprendiz` con un `Curso`, guardaba `fecha`, `estado` y una lista interna de calificaciones (`__calificaciones`), y calculaba el promedio y si el estudiante estaba `Pendiente`, `Aprobado` o `Reprobado`.
  - `Calificacion`: validaba que cada nota fuera un número válido entre `0.0` y `5.0`.
  - `GestionAcademica` y `RepositorioMemoria`: coordinaban los menús de consola (`Profesores`, `Aprendices`, `Cursos`, `Inscripciones`, `Rendimiento del aprendiz` y `Menú del profesor`).
- **¿Cómo guardaba los datos?** Todo se guardaba en diccionarios en memoria RAM (`self.__datos = {}`) dentro de `RepositorioMemoria`.
- **¿Por qué presentaba problemas?**
  1. Al cerrar la terminal, **toda la información desaparecía**.
  2. No había un motor de base de datos que impidiera datos inconsistentes o borrados accidentales desde fuera del programa.
  3. Solo se podía usar desde una única pantalla de consola y no desde aplicaciones web, móviles u otros clientes.

---

## 2. ¿Qué entidades se definieron y cómo se relacionan?

Para resolver esas limitaciones y cumplir las 7 entidades mínimas del diseño académico, la base de datos se organizó en:

1. **`personas`**: guarda los datos personales básicos (`nombre`, `documento`, `edad`) que comparten profesores y aprendices.
2. **`profesores`**: guarda los datos propios del docente (`profesion`, `codigo`, `especialidad`) vinculados a su persona.
3. **`aprendices`**: guarda los datos propios del estudiante (`contacto`) vinculados a su persona.
4. **`modalidades`**: catálogo de modalidades de formación (`Formación titulada` y `Formación complementaria`).
5. **`cursos`**: cursos ofrecidos, con su profesor responsable y modalidad.
6. **`inscripciones`**: registra qué aprendiz está inscrito en qué curso, en qué fecha y con qué estado (`Activa`, `Retirada`, `Finalizada`).
7. **`calificaciones`**: guarda cada nota numérica (`0.00` a `5.00`) obtenida dentro de una inscripción.

### Tipos de relaciones en el diseño
- **Uno a uno (`1:1`):**
  - Una `persona` corresponde a lo sumo a un `profesor` (`personas` ↔ `profesores`, clave única en `id_personas`).
  - Una `persona` corresponde a lo sumo a un `aprendiz` (`personas` ↔ `aprendices`, clave única en `id_personas`).
- **Uno a muchos (`1:N`):**
  - Un `profesor` puede dictar muchos `cursos`, pero cada curso tiene un solo profesor responsable.
  - Una `modalidad` agrupa muchos `cursos`, pero cada curso tiene una modalidad.
  - Una `inscripcion` acumula muchas `calificaciones`, pero cada nota pertenece a una sola inscripción.
- **Muchos a muchos (`N:M`) resuelta con `inscripciones`:**
  - Un `aprendiz` puede inscribirse en varios `cursos` y un `curso` tiene muchos `aprendices`. Como las bases de datos relacionales no conectan N:M directamente, esa relación se resuelve con la tabla intermedia `inscripciones`, impidiendo que el mismo aprendiz se inscriba dos veces en el mismo curso.

---

## 3. Modelo relacional y Diccionario de datos

### Modelo relacional resumido
- **personas** (<u>id_personas</u>, nombre, documento *[UQ]*, edad, creado_en)
- **profesores** (<u>id_profesores</u>, *id_personas* **[FK, UQ]**, profesion, codigo *[UQ]*, especialidad)
- **aprendices** (<u>id_aprendices</u>, *id_personas* **[FK, UQ]**, contacto)
- **modalidades** (<u>id_modalidades</u>, nombre *[UQ]*)
- **cursos** (<u>id_cursos</u>, *id_profesores* **[FK]**, *id_modalidades* **[FK]**, codigo *[UQ]*, nombre, descripcion, duracion_horas, creado_en)
- **inscripciones** (<u>id_inscripciones</u>, *id_aprendices* **[FK, UQ par]**, *id_cursos* **[FK, UQ par]**, fecha, estado, creado_en)
- **calificaciones** (<u>id_calificaciones</u>, *id_inscripciones* **[FK, UQ par]**, numero *[UQ par]*, valor, creado_en)

### Diccionario de datos (implementado en `sql/schema.sql`)

#### `personas`
| Campo | ¿Para qué sirve? | Tipo | Tamaño | ¿Acepta nulos? | Restricciones | Clave |
|---|---|---|---|---|---|---|
| `id_personas` | Número único que identifica a la persona | `BIGSERIAL` | 8 bytes | No | Autoincremental | PK |
| `nombre` | Nombre completo de la persona | `VARCHAR` | 120 | No | No puede quedar vacío | — |
| `documento` | Número de identificación | `VARCHAR` | 30 | No | No se puede repetir, no vacío | UQ |
| `edad` | Edad en años | `INTEGER` | 4 bytes | No | Mayor que `0` | — |
| `creado_en` | Fecha y hora de registro | `TIMESTAMPTZ` | 8 bytes | No | Toma la fecha/hora actual | — |

#### `profesores`
| Campo | ¿Para qué sirve? | Tipo | Tamaño | ¿Acepta nulos? | Restricciones | Clave |
|---|---|---|---|---|---|---|
| `id_profesores` | Identificador único del profesor | `BIGSERIAL` | 8 bytes | No | Autoincremental | PK |
| `id_personas` | Enlace 1:1 con su registro en `personas` | `BIGINT` | 8 bytes | No | Único, borrado en cascada desde `personas` | FK / UQ |
| `profesion` | Título o profesión del docente | `VARCHAR` | 120 | No | No puede quedar vacío | — |
| `codigo` | Código institucional del docente | `VARCHAR` | 30 | No | No se puede repetir, no vacío | UQ |
| `especialidad` | Área principal de enseñanza | `VARCHAR` | 120 | No | No puede quedar vacío | — |

#### `aprendices`
| Campo | ¿Para qué sirve? | Tipo | Tamaño | ¿Acepta nulos? | Restricciones | Clave |
|---|---|---|---|---|---|---|
| `id_aprendices` | Identificador único del aprendiz | `BIGSERIAL` | 8 bytes | No | Autoincremental | PK |
| `id_personas` | Enlace 1:1 con su registro en `personas` | `BIGINT` | 8 bytes | No | Único, borrado en cascada desde `personas` | FK / UQ |
| `contacto` | Correo o teléfono del aprendiz | `VARCHAR` | 120 | No | No puede quedar vacío | — |

#### `modalidades`
| Campo | ¿Para qué sirve? | Tipo | Tamaño | ¿Acepta nulos? | Restricciones | Clave |
|---|---|---|---|---|---|---|
| `id_modalidades` | Identificador único de la modalidad | `BIGSERIAL` | 8 bytes | No | Autoincremental | PK |
| `nombre` | Tipo de formación (`Formación titulada` / `Formación complementaria`) | `VARCHAR` | 40 | No | Único, no vacío | UQ |

#### `cursos`
| Campo | ¿Para qué sirve? | Tipo | Tamaño | ¿Acepta nulos? | Restricciones | Clave |
|---|---|---|---|---|---|---|
| `id_cursos` | Identificador único del curso | `BIGSERIAL` | 8 bytes | No | Autoincremental | PK |
| `id_profesores` | Profesor responsable del curso | `BIGINT` | 8 bytes | No | Impide borrar profesor si tiene cursos | FK |
| `id_modalidades` | Modalidad del curso | `BIGINT` | 8 bytes | No | Impide borrar modalidad en uso | FK |
| `codigo` | Código único del curso | `VARCHAR` | 30 | No | Único, no vacío | UQ |
| `nombre` | Nombre del curso | `VARCHAR` | 150 | No | No vacío | — |
| `descripcion` | Resumen de lo que enseña el curso | `TEXT` | Variable | No | No vacío | — |
| `duracion_horas` | Cantidad de horas del curso | `INTEGER` | 4 bytes | No | Mayor que `0` | — |
| `creado_en` | Fecha y hora de creación | `TIMESTAMPTZ` | 8 bytes | No | Toma la fecha/hora actual | — |

#### `inscripciones`
| Campo | ¿Para qué sirve? | Tipo | Tamaño | ¿Acepta nulos? | Restricciones | Clave |
|---|---|---|---|---|---|---|
| `id_inscripciones` | Identificador único de la inscripción | `BIGSERIAL` | 8 bytes | No | Autoincremental | PK |
| `id_aprendices` | Aprendiz inscrito | `BIGINT` | 8 bytes | No | Impide borrar aprendiz inscrito; par único con curso | FK / UQ |
| `id_cursos` | Curso donde se inscribió | `BIGINT` | 8 bytes | No | Impide borrar curso con inscritos; par único con aprendiz | FK / UQ |
| `fecha` | Día en que se inscribió | `DATE` | 4 bytes | No | Toma la fecha actual por defecto | — |
| `estado` | Situación actual de la matrícula | `VARCHAR` | 20 | No | Solo `Activa`, `Retirada` o `Finalizada` | — |
| `creado_en` | Fecha y hora de registro | `TIMESTAMPTZ` | 8 bytes | No | Toma la fecha/hora actual | — |

#### `calificaciones`
| Campo | ¿Para qué sirve? | Tipo | Tamaño | ¿Acepta nulos? | Restricciones | Clave |
|---|---|---|---|---|---|---|
| `id_calificaciones` | Identificador único de la nota | `BIGSERIAL` | 8 bytes | No | Autoincremental | PK |
| `id_inscripciones` | Inscripción a la que pertenece la nota | `BIGINT` | 8 bytes | No | Si se borra la inscripción, se borran sus notas (`CASCADE`) | FK / UQ |
| `numero` | Orden de la nota (`1`, `2`, `3`...) | `INTEGER` | 4 bytes | No | `>= 1` y único por inscripción | UQ |
| `valor` | Nota obtenida | `NUMERIC` | `(3, 2)` | No | Entre `0.00` y `5.00` | — |
| `creado_en` | Fecha y hora de registro | `TIMESTAMPTZ` | 8 bytes | No | Toma la fecha/hora actual | — |

---

## 4. ¿Cómo se aplicó la normalización (1FN, 2FN y 3FN)?

- **Primera Forma Normal (1FN) — Un solo dato por casilla y sin columnas repetidas:**
  En el programa inicial, cada inscripción guardaba una lista de notas en memoria. En lugar de crear columnas repetidas como `nota1`, `nota2`, `nota3` dentro de `inscripciones`, cada nota se guarda como una fila aparte en `calificaciones`. Además, todas las tablas tienen clave primaria única.
- **Segunda Forma Normal (2FN) — Cada dato depende de la clave completa:**
  Todas las tablas tienen un identificador propio (`id_*`), de modo que ningún dato depende solo de una parte de la clave. En `inscripciones`, la `fecha` y el `estado` describen específicamente la matrícula completa de ese aprendiz en ese curso.
- **Tercera Forma Normal (3FN) — Sin datos duplicados ni valores calculados guardados:**
  - Los datos personales (`nombre`, `documento`, `edad`) están una sola vez en `personas`, no repetidos en `profesores` y `aprendices`.
  - El texto de la modalidad está una sola vez en `modalidades`, no repetido en cada fila de `cursos`.
  - En `cursos` e `inscripciones` solo se guardan las claves foráneas (`id_profesores`, `id_aprendices`, `id_cursos`), sin copiar nombres ni documentos.
  - El **promedio** y el resultado (**`Pendiente`**, **`Aprobado`** o **`Reprobado`**) no se guardan en una columna fija, sino que se calculan en el momento desde `calificaciones` (exigiendo mínimo 3 notas y promedio ≥ `3.0`). Así nunca quedan desactualizados si se modifica una nota.

---

## 5. ¿Por qué se eligió PostgreSQL 16 y cómo cumple POO, SOLID y API sin frameworks?

- **Elección de PostgreSQL 16:** se eligió porque es un gestor relacional sólido preparado para múltiples clientes conectados al mismo tiempo mediante una API, garantiza transacciones seguras (ACID), protege la precisión exacta de las notas (`NUMERIC(3, 2)`) y hace cumplir automáticamente las claves foráneas, únicas (`UNIQUE`) y reglas (`CHECK`).
- **4 Pilares de POO:**
  - *Abstracción:* clase abstracta `Persona` y contratos abstractos de repositorios.
  - *Encapsulamiento:* atributos privados (`__`) con validaciones al construir las entidades.
  - *Herencia:* `Profesor` y `Aprendiz` heredan de `Persona`.
  - *Polimorfismo:* `obtener_rol()` y `mostrar_informacion()` cambian según el tipo de persona, y `GestionAcademica` funciona igual tanto con repositorios en memoria como con repositorios en PostgreSQL.
- **5 Principios SOLID:** responsabilidades separadas por capas (`domain`, `repositories`, `services`, `api`), extensión limpia sin dañar código base, sustitución intercambiable de repositorios (`Memoria` / `Postgres`), interfaces pequeñas por entidad y lógica de negocio desacoplada de PostgreSQL y HTTP mediante inyección de dependencias.
- **API REST manual sin frameworks automáticos:** toda la capa web (`src/api/` y `main.py`) usa únicamente la biblioteca estándar de Python (`http.server`, `urllib.parse`, `json`) y `psycopg` para SQL explícito, cumpliendo la restricción del proyecto.
