-- Esquema relacional del Sistema de Gestión Académica (PostgreSQL 16)
-- Normalizado en 3FN con entidades:
-- personas, profesores, aprendices, modalidades, cursos, inscripciones y calificaciones.

CREATE TABLE IF NOT EXISTS personas (
    id_personas BIGSERIAL PRIMARY KEY,
    nombre VARCHAR(120) NOT NULL CHECK (LENGTH(BTRIM(nombre)) > 0),
    documento VARCHAR(30) NOT NULL UNIQUE CHECK (LENGTH(BTRIM(documento)) > 0),
    edad INTEGER NOT NULL CHECK (edad > 0),
    creado_en TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS profesores (
    id_profesores BIGSERIAL PRIMARY KEY,
    id_personas BIGINT NOT NULL UNIQUE REFERENCES personas (id_personas) ON DELETE CASCADE,
    profesion VARCHAR(120) NOT NULL CHECK (LENGTH(BTRIM(profesion)) > 0),
    codigo VARCHAR(30) NOT NULL UNIQUE CHECK (LENGTH(BTRIM(codigo)) > 0),
    especialidad VARCHAR(120) NOT NULL CHECK (LENGTH(BTRIM(especialidad)) > 0)
);

CREATE TABLE IF NOT EXISTS aprendices (
    id_aprendices BIGSERIAL PRIMARY KEY,
    id_personas BIGINT NOT NULL UNIQUE REFERENCES personas (id_personas) ON DELETE CASCADE,
    contacto VARCHAR(120) NOT NULL CHECK (LENGTH(BTRIM(contacto)) > 0)
);

CREATE TABLE IF NOT EXISTS modalidades (
    id_modalidades BIGSERIAL PRIMARY KEY,
    nombre VARCHAR(40) NOT NULL UNIQUE CHECK (LENGTH(BTRIM(nombre)) > 0)
);

CREATE TABLE IF NOT EXISTS cursos (
    id_cursos BIGSERIAL PRIMARY KEY,
    id_profesores BIGINT NOT NULL REFERENCES profesores (id_profesores) ON DELETE RESTRICT,
    id_modalidades BIGINT NOT NULL REFERENCES modalidades (id_modalidades) ON DELETE RESTRICT,
    codigo VARCHAR(30) NOT NULL UNIQUE CHECK (LENGTH(BTRIM(codigo)) > 0),
    nombre VARCHAR(150) NOT NULL CHECK (LENGTH(BTRIM(nombre)) > 0),
    descripcion TEXT NOT NULL CHECK (LENGTH(BTRIM(descripcion)) > 0),
    duracion_horas INTEGER NOT NULL CHECK (duracion_horas > 0),
    creado_en TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS inscripciones (
    id_inscripciones BIGSERIAL PRIMARY KEY,
    id_aprendices BIGINT NOT NULL REFERENCES aprendices (id_aprendices) ON DELETE RESTRICT,
    id_cursos BIGINT NOT NULL REFERENCES cursos (id_cursos) ON DELETE RESTRICT,
    fecha DATE NOT NULL DEFAULT CURRENT_DATE,
    estado VARCHAR(20) NOT NULL DEFAULT 'Activa' CHECK (
        estado IN ('Activa', 'Retirada', 'Finalizada')
    ),
    creado_en TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    CONSTRAINT uq_inscripcion_aprendiz_curso UNIQUE (id_aprendices, id_cursos)
);

CREATE TABLE IF NOT EXISTS calificaciones (
    id_calificaciones BIGSERIAL PRIMARY KEY,
    id_inscripciones BIGINT NOT NULL REFERENCES inscripciones (id_inscripciones) ON DELETE CASCADE,
    numero INTEGER NOT NULL CHECK (numero >= 1),
    valor NUMERIC(3, 2) NOT NULL CHECK (valor >= 0.00 AND valor <= 5.00),
    creado_en TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    CONSTRAINT uq_calificacion_inscripcion_numero UNIQUE (id_inscripciones, numero)
);

CREATE INDEX IF NOT EXISTS idx_cursos_id_profesores ON cursos (id_profesores);
CREATE INDEX IF NOT EXISTS idx_cursos_id_modalidades ON cursos (id_modalidades);
CREATE INDEX IF NOT EXISTS idx_inscripciones_id_aprendices ON inscripciones (id_aprendices);
CREATE INDEX IF NOT EXISTS idx_inscripciones_id_cursos ON inscripciones (id_cursos);
CREATE INDEX IF NOT EXISTS idx_calificaciones_id_inscripciones ON calificaciones (id_inscripciones);

-- Catálogo inicial de modalidades del sistema
INSERT INTO modalidades (nombre)
VALUES
    ('Formación titulada'),
    ('Formación complementaria')
ON CONFLICT (nombre) DO NOTHING;
