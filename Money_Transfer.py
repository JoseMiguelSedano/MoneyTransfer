"Proyecto Money Transfer"

import pyodbc
from datetime import datetime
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
        """ Getter ID """
        return self.__id

    @property
    def tipo(self):
        """ Getter Tipo """
        return self.__tipo

    @property
    def monto(self):
        """ Getter Monto """
        return self.__monto

    @property
    def categoria(self):
        """ Getter Categoría """
        return self.__categoria

    @property
    def fecha(self):
        """ Getter Fecha """
        return self.__fecha

    @abstractmethod
    def mostrar_tipo(self):
        "Mostrar tipo"


class Ingreso(Transaccion):
    """ Clase Hija de Transaccion """
    def mostrar_tipo(self):
        return "Ingreso"


class Gasto(Transaccion):
    """ Clase Hija de Transaccion """
    def mostrar_tipo(self):
        return "Gasto"


def conexion_db():
    """ Función para la conexión con la base de datos """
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
    while True:
        correo_usuario = input("Ingrese un correo: ")
        if "@" not in correo_usuario:
            print("El correo debe contener @")
            print()
            continue
        break
    while True:
        pin = input("Ingrese un PIN: ")
        if not pin.isdigit():
            print("El PIN debe solamente dígitos")
            print()
            continue
        pin = int(pin)
        break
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
    print()
    print("Registro completado exitosamente!")
    print(f"Nuevo usuario registrado: {usuario['nombre']}")
    print()
    return usuario

# Inicio de sesión de usuario


def inicio_sesion_usuario(conexion):
    """ Función para el inicio de la sesión del usuario """
    print()
    print("<<< MENU DE INICIO DE SESIÓN >>")

    while True:
        nombre_usuario = input("Ingrese su usuario: ")
        pin_usuario = input("Ingrese su PIN: ")

        cursor = conexion.cursor()
        busqueda_usuario = "SELECT id_usuario AS ID, nombre_usuario AS Usuario FROM Usuarios WHERE nombre_usuario = ? AND pin = ?"
        cursor.execute(busqueda_usuario, (nombre_usuario, pin_usuario))
        usuario_encontrado = cursor.fetchone()

        if usuario_encontrado:
            print()
            print(f"Bienvenido, {usuario_encontrado[1]}")
            return usuario_encontrado
        else:
            print("Error: Usuario o PIN incorrectos. Intente nuevamente")
            print()
            continue


def menu(conexion):
    "Funcion del menu principal"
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
                tipo = input("Ingrese el tipo de transaccion a realizar (I / G): ").upper()

                if tipo == "I":
                    print("Tipo de transacción: Ingreso")
                    nombre_tipo = "Ingreso"
                elif tipo == "G":
                    print("Tipo de transacción: Gasto")
                    nombre_tipo = "Gasto"
                else:
                    print("Tipo de transacción inválido. Intente nuevamente")
                    print()
                    continue

                while True:
                    try:
                        monto = float(input("Ingrese el monto: "))
                        break
                    except ValueError:
                        print("Error. El monto debe ser entero o decimal")
                        print()

                categoria = input("Ingrese la categoría: ")

                while True:
                    try:
                        fecha = input("Ingrese la fecha (DD/MM/AAAA): ")
                        fecha_validada = datetime.strptime(fecha, "%d/%m/%Y")
                        break
                    except ValueError:
                        print("Error. Debe ingresar la fecha en el formato correcto")
                        print()

                cursor = conexion.cursor()
                consulta_sql = "INSERT INTO Transacciones (id_usuario, tipo_transaccion, monto_transaccion, categoria_transaccion, fecha_transaccion) VALUES (?, ?, ?, ?, ?)"
                datos_a_guardar = (usuario_actual[0], nombre_tipo, monto, categoria, fecha_validada)
                cursor.execute(consulta_sql, datos_a_guardar)
                conexion.commit()

                if tipo == "I":
                    nueva_transaccion = Ingreso(0, "Ingreso", monto, categoria, fecha)
                else:
                    nueva_transaccion = Gasto(0, "Gasto", monto, categoria, fecha)

                print(f"{nueva_transaccion.mostrar_tipo()} registrado")
                print()
                break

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
            conexion.close()
            print()
            break

        else:
            print("Opción no valida, intente nuevamente")
            print()


conexion = conexion_db()
if conexion:
    menu(conexion)
