-- Creación de la base de datos Money Transfer

CREATE DATABASE MoneyTransfer;

USE MoneyTransfer;

-- Creacion de las tablas

CREATE TABLE Usuarios (
    id_usuario INT IDENTITY(1,1) PRIMARY KEY,
    nombre_usuario VARCHAR(100) UNIQUE NOT NULL,
    correo_usuario VARCHAR(200) UNIQUE NOT NULL,
    pin INT NOT NULL,
);

CREATE TABLE Transacciones (
    id_transaccion INT IDENTITY(1,1) PRIMARY KEY,
    id_usuario INT NOT NULL,
    tipo_transaccion VARCHAR(50) NOT NULL,
    monto_transaccion DECIMAL(10, 2) NOT NULL,
    categoria_transaccion VARCHAR(50) NOT NULL,
    fecha_transaccion DATE NOT NULL,
    FOREIGN KEY (id_usuario) REFERENCES Usuarios(id_usuario)
);

-- Consultas para verificar los usuarios y sus transacciones

SELECT 
    id_usuario AS ID,
    nombre_usuario AS Usuario,
    correo_usuario AS Correo_Electronico
FROM dbo.Usuarios;

SELECT 
    id_transaccion AS ID,
    nombre_usuario AS Usuario,
    monto_transaccion AS Monto,
    tipo_transaccion AS Tipo,
    categoria_transaccion AS Categoria
FROM dbo.Transacciones AS T 
INNER JOIN Usuarios AS U 
ON T.id_usuario = U.id_usuario;
