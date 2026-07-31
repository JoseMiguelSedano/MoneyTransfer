"Proyecto Money Transfer"

import pyodbc
from abc import ABC, abstractmethod


class Transaccion(ABC):
    "Clase Transaccion"
    def __init__(self, id, tipo, monto, categoria, fecha):
        self.__id = id
        self.__tipo = tipo
        self.__monto = monto
        self.__categoria = categoria
        self.__fecha = fecha

    @property
    def id(self):
        return self.__id

    @property
    def tipo(self):
        return self.__tipo

    @property
    def monto(self):
        return self.__monto

    @property
    def categoria(self):
        return self.__categoria

    @property
    def fecha(self):
        return self.__fecha

    @abstractmethod
    def mostrar_tipo(self):
        "Mostrar tipo"


class Ingreso(Transaccion):
    def mostrar_tipo(self):
        return "Ingreso"


class Gasto(Transaccion):
    def mostrar_tipo(self):
        return "Gasto"


def conexion_db():
    try:
        conexion = pyodbc.connect(
            'DRIVER={SQL Server};'
            'SERVER=.;'
            'DATABASE=MoneyTransfer;'
            'Trusted_Connection=yes;'
        )
        print()
        print("Conexión exitosa a la base de datos de Money Transfer")
        print()
        return conexion

    except Exception as e:
        print(f"Ocurrió un error al conectar: {e}")
        return None

# Registro de usuario


def registro_usuario(conexion):
    """ Función para el registro de usuario """
    print()
    print("<<< MENU DE REGISTRO >>")
    correo_usuario = input("Ingrese un correo: ")
    pin = int(input("Ingrese un PIN: "))
    nombre_usuario = input("Ingrese el nombre que desea para su usuario: ")
    usuario = {
        "nombre": nombre_usuario,
        "correo": correo_usuario,
        "pin": pin
    }
    cursor = conexion.cursor()
    consulta_sql = "INSERT INTO Usuarios (nombre_usuario, correo_usuario, pin) VALUES (?, ?, ?)"
    datos_a_guardar = (usuario["nombre"], usuario["correo"], usuario["pin"])
    cursor.execute(consulta_sql, datos_a_guardar)
    conexion.commit()
    print("Registro completado exitosamente!")
    print(f"Nuevo usuario registrado: {usuario['nombre']}")
    return usuario

# Inicio de sesión de usuario


def inicio_sesion_usuario(conexion):
    """ Función para el inicio de la sesión del usuario """
    print()
    print("<<< MENU DE INICIO DE SESIÓN >>")
    nombre_usuario = input("Ingrese su usuario: ")
    pin_usuario = input("Ingrese su PIN: ")

    cursor = conexion.cursor()
    busqueda_usuario = "SELECT id_usuario AS ID, nombre_usuario AS Usuario FROM Usuarios WHERE nombre_usuario = ? AND pin = ?"
    cursor.execute(busqueda_usuario, (nombre_usuario, pin_usuario))
    usuario_encontrado = cursor.fetchone()

    if usuario_encontrado:
        print(f"Bienvenido, {usuario_encontrado[1]}")
        return usuario_encontrado
    else:
        print("Error: Usuario o PIN incorrectos")
        return None


def menu(conexion):
    "Funcion del menu principal"
    saldo = 0.0
    usuario_actual = None

    while True:
        print("Bienvenido al sistema de Money Transfer")
        op_reglog = input("Por favor, escriba la letra R para registrarse o la letra E si ya está registrado: ").upper()
        if op_reglog == "R":
            registro_usuario(conexion)
        elif op_reglog == "E":
            usuario_actual = inicio_sesion_usuario(conexion)
            if usuario_actual is not None:
                break
        if op_reglog != "R" and op_reglog != "E":
            print("Error, ingrese una letra correcta.")
            print()

    while True:
        print()
        print("<<< MONEY TRANSFER >>>")
        print("1. Transaccion")
        print("2. Saldo")
        print("3. Salir")

        opcion = input("Ingrese una opción: ")

        if opcion == "1":
            while True:
                tipo = input("Ingrese el tipo de transaccion a realizar (I / G): ")
                if tipo == 'I':
                    print("Tipo de transacción: Ingreso")
                    monto = float(input("Ingrese el monto: "))
                    categoria = input("Ingrese la categoría: ")
                    fecha = input("Ingrese la fecha: ")
                    nuevo_ingreso = Ingreso(0, "Ingreso", monto, categoria, fecha)
                    print(f"{nuevo_ingreso.mostrar_tipo()} registrado")
                    print()
                    cursor = conexion.cursor()
                    consulta_sql = "INSERT INTO Transacciones (id_usuario, tipo_transaccion, monto_transaccion, categoria_transaccion, fecha_transaccion) VALUES (?, ?, ?, ?, ?)"
                    datos_a_guardar = (usuario_actual[0], "Ingreso", monto, categoria, fecha)
                    cursor.execute(consulta_sql, datos_a_guardar)
                    conexion.commit()
                    saldo += nuevo_ingreso.monto
                    break

                elif tipo == 'G':
                    print("Tipo de transacción: Gasto")
                    monto = float(input("Ingrese el monto: "))
                    categoria = input("Ingrese la categoría: ")
                    fecha = input("Ingrese la fecha: ")
                    nuevo_gasto = Gasto(0, "Gasto", monto, categoria, fecha)
                    print(f"{nuevo_gasto.mostrar_tipo()} registrado")
                    print()
                    cursor = conexion.cursor()
                    consulta_sql = "INSERT INTO Transacciones (id_usuario, tipo_transaccion, monto_transaccion, categoria_transaccion, fecha_transaccion) VALUES (?, ?, ?, ?, ?)"
                    datos_a_guardar = (usuario_actual[0], "Gasto", monto, categoria, fecha)
                    cursor.execute(consulta_sql, datos_a_guardar)
                    conexion.commit()
                    saldo -= nuevo_gasto.monto
                    break

                else:
                    print("Tipo de transacción no válido. Intente nuevamente")
                    print()

        elif opcion == "2":
            cursor = conexion.cursor()

            ingreso_usuario = "SELECT ISNULL(SUM(monto_transaccion), 0) AS Saldo FROM Transacciones WHERE id_usuario = ? AND tipo_transaccion = 'Ingreso'"
            cursor.execute(ingreso_usuario, (usuario_actual[0],))
            ingresos = cursor.fetchone()
            total_ingresos = ingresos[0]

            gasto_usuario = "SELECT ISNULL(SUM(monto_transaccion), 0) AS Saldo FROM Transacciones WHERE id_usuario = ? AND tipo_transaccion = 'Gasto'"
            cursor.execute(gasto_usuario, (usuario_actual[0],))
            gastos = cursor.fetchone()
            total_gastos = gastos[0]

            saldo_usuario = total_ingresos - total_gastos

            print(f"Tu saldo actual es: {saldo_usuario}")
            print()

        elif opcion == "3":
            print("Gracias por usar Money Transfer")
            print("Hasta luego :D")
            print()
            break
        else:
            print("Opción no valida, intente nuevamente")
            print()


conexion = conexion_db()
menu(conexion)
