-- Creación de la base de datos Money Transfer

CREATE DATABASE MoneyTransfer;

USE MoneyTransfer;

-- Creacion de las tablas

CREATE TABLE Transacciones (
    id_transaccion INT IDENTITY(1,1) PRIMARY KEY,
    tipo_transaccion VARCHAR(50) NOT NULL,
    monto_transaccion DECIMAL(10, 2) NOT NULL,
    categoria_transaccion VARCHAR(50) NOT NULL,
    fecha_transaccion DATE NOT NULL
)

SELECT 
    id_transaccion AS ID,
    monto_transaccion AS Monto,
    tipo_transaccion AS Tipo,
    categoria_transaccion AS Categoria
FROM dbo.Transacciones;
