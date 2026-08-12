""" Conexión con la base de datos """

import pyodbc


def conexion_db():
    """ Función para la conexión con la base de datos """
    try:
        conexion = pyodbc.connect(
            'DRIVER={SQL Server};'
            'SERVER=.;'
            'DATABASE=MoneyTransfer;'
            'Trusted_Connection=yes;'
        )
        return conexion

    except pyodbc.Error as e:
        print(f"Ocurrió un error al conectar: {e}")
        return None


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
