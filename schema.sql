PRAGMA foreign_keys = ON;

BEGIN;

CREATE TABLE Usuarios (
    id_usuario INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL CHECK (length(trim(nombre)) > 0),
    correo TEXT NOT NULL COLLATE NOCASE UNIQUE
        CHECK (length(trim(correo)) > 0 AND instr(correo, '@') > 1),
    pin_hash TEXT NOT NULL CHECK (length(trim(pin_hash)) > 0),
    fecha_creacion TEXT NOT NULL DEFAULT (datetime('now'))
);

CREATE TABLE Medios (
    id_medio INTEGER PRIMARY KEY AUTOINCREMENT,
    id_usuario INTEGER NOT NULL,
    nombre TEXT NOT NULL COLLATE NOCASE CHECK (length(trim(nombre)) > 0),
    tipo TEXT CHECK (
        tipo IS NULL OR tipo IN ('efectivo', 'banco', 'billetera digital', 'tarjeta')
    ),
    CONSTRAINT uq_medios_usuario_nombre UNIQUE (id_usuario, nombre),
    CONSTRAINT uq_medios_id_usuario UNIQUE (id_medio, id_usuario),
    CONSTRAINT fk_medios_usuario FOREIGN KEY (id_usuario)
        REFERENCES Usuarios (id_usuario) ON DELETE CASCADE
);

CREATE TABLE Categorias (
    id_categoria INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL COLLATE NOCASE CHECK (length(trim(nombre)) > 0),
    tipo TEXT NOT NULL CHECK (tipo IN ('Ingreso', 'Gasto')),
    CONSTRAINT uq_categorias_nombre_tipo UNIQUE (nombre, tipo),
    CONSTRAINT uq_categorias_id_tipo UNIQUE (id_categoria, tipo)
);

CREATE TABLE Transacciones (
    id_transaccion INTEGER PRIMARY KEY AUTOINCREMENT,
    id_usuario INTEGER NOT NULL,
    id_medio INTEGER NOT NULL,
    id_categoria INTEGER NOT NULL,
    tipo TEXT NOT NULL CHECK (tipo IN ('Ingreso', 'Gasto')),
    monto INTEGER NOT NULL CHECK (typeof(monto) = 'integer' AND monto > 0),
    fecha TEXT NOT NULL DEFAULT (datetime('now')),
    nota TEXT,
    CONSTRAINT fk_transacciones_usuario FOREIGN KEY (id_usuario)
        REFERENCES Usuarios (id_usuario) ON DELETE RESTRICT,
    CONSTRAINT fk_transacciones_medio_usuario FOREIGN KEY (id_medio, id_usuario)
        REFERENCES Medios (id_medio, id_usuario) ON DELETE RESTRICT,
    CONSTRAINT fk_transacciones_categoria_tipo FOREIGN KEY (id_categoria, tipo)
        REFERENCES Categorias (id_categoria, tipo) ON DELETE RESTRICT
);

CREATE INDEX idx_transacciones_usuario_fecha
    ON Transacciones (id_usuario, fecha);

CREATE INDEX idx_transacciones_medio_usuario
    ON Transacciones (id_medio, id_usuario);

CREATE INDEX idx_transacciones_categoria_tipo
    ON Transacciones (id_categoria, tipo);

COMMIT;
