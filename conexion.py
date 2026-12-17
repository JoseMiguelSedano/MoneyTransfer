""" Conexión con la base de datos """

import hashlib
import hmac
import secrets
import sqlite3
from contextlib import closing
from pathlib import Path

DB_PATH = Path(__file__).with_name("money_transfer.db")


def conectar():
    """ Función para la conexión con la base de datos """
    conexion = sqlite3.connect(DB_PATH)
    conexion.execute("PRAGMA foreign_keys = ON;")
    return conexion


def inicializar_db():
    with closing(conectar()) as conexion:
        with conexion:
            conexion.executescript("""
                CREATE TABLE IF NOT EXISTS Usuarios (
                    id_usuario INTEGER PRIMARY KEY AUTOINCREMENT,
                    nombre_usuario TEXT UNIQUE NOT NULL,
                    correo_usuario TEXT UNIQUE NOT NULL,
                    pin_hash TEXT NOT NULL
                );

                CREATE TABLE IF NOT EXISTS Transacciones (
                    id_transaccion INTEGER PRIMARY KEY AUTOINCREMENT,
                    id_usuario INTEGER NOT NULL,
                    tipo_transaccion TEXT NOT NULL CHECK (tipo_transaccion IN ('Ingreso', 'Gasto')),
                    monto_centavos INTEGER NOT NULL CHECK (monto_centavos > 0),
                    categoria_transaccion TEXT NOT NULL,
                    fecha_transaccion TEXT NOT NULL,
                    FOREIGN KEY (id_usuario) REFERENCES Usuarios(id_usuario)
                );
            """)


def hashear_pin(pin: str) -> str:
    salt = secrets.token_hex(16)
    digest = hashlib.scrypt(pin.encode(), salt=salt.encode(), n=2**14, r=8, p=1).hex()
    return f"{salt}:{digest}"


def verificar_pin(pin: str, pin_guardado: str) -> bool:
    salt, digest_real = pin_guardado.split(":")
    digest_ingresado = hashlib.scrypt(pin.encode(), salt=salt.encode(), n=2**14, r=8, p=1).hex()
    return hmac.compare_digest(digest_ingresado, digest_real)


def guardar_registro(usuario):
    """ Función para guardar el registro de usuario """
    conector = conexion_db()
    cursor = conector.cursor()
    consulta_sql = """INSERT INTO Usuarios (nombre_usuario, correo_usuario, pin)
                    VALUES (?, ?, ?)"""
    datos_a_guardar = (usuario["nombre"], usuario["correo"], usuario["pin"])
    cursor.execute(consulta_sql, datos_a_guardar)
    conector.commit()
    print()
    print("Registro completado exitosamente!")
    print(f"Nuevo usuario registrado: {usuario['nombre']}")
    print()


def iniciar_sesion(nombre_usuario, pin):
    """ Función para consultar si el usuario se encuentra registrado en la base de datos """
    conector = conexion_db()
    cursor = conector.cursor()
    busqueda_usuario = """SELECT id_usuario AS ID, nombre_usuario AS Usuario
    FROM Usuarios
    WHERE nombre_usuario = ? AND pin = ?"""
    cursor.execute(busqueda_usuario, (nombre_usuario, pin))
    usuario_encontrado = cursor.fetchone()
    return usuario_encontrado


def guardar_transaccion(usuario_actual, nombre_tipo, monto, categoria, fecha_validada):
    """ Función para guardar la transacción hecha en la base de datos """
    conector = conexion_db()
    cursor = conector.cursor()
    consulta_sql = """INSERT INTO Transacciones (id_usuario, tipo_transaccion, monto_transaccion, categoria_transaccion, fecha_transaccion)
    VALUES (?, ?, ?, ?, ?)"""
    datos_a_guardar = (usuario_actual[0], nombre_tipo, monto, categoria, fecha_validada)
    cursor.execute(consulta_sql, datos_a_guardar)
    conector.commit()


def saldo(usuario_actual):
    """ Función para consultar el saldo de determinado usuario """
    conector = conexion_db()
    cursor = conector.cursor()

    ingreso_usuario = """SELECT ISNULL(SUM(monto_transaccion), 0) AS Saldo
    FROM Transacciones 
    WHERE id_usuario = ? AND tipo_transaccion = 'Ingreso'"""
    cursor.execute(ingreso_usuario, (usuario_actual[0],))
    ingresos = cursor.fetchone()
    total_ingresos = ingresos[0]

    gasto_usuario = """SELECT ISNULL(SUM(monto_transaccion), 0) AS Saldo
    FROM Transacciones
    WHERE id_usuario = ? AND tipo_transaccion = 'Gasto'"""
    cursor.execute(gasto_usuario, (usuario_actual[0],))
    gastos = cursor.fetchone()
    total_gastos = gastos[0]

    saldo_usuario = total_ingresos - total_gastos

    print(f"Tu saldo actual es: {saldo_usuario}")
    print()
