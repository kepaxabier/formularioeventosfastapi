import logging

import mysql.connector
from mysql.connector import errorcode

from app.database.connection import get_connection
from app.models.cliente import Cliente
from app.schemas.cliente import ClienteCreate

logger = logging.getLogger(__name__)


class TelefonoDuplicadoError(Exception):
    pass


class ErrorBaseDatos(Exception):
    pass


def registrar_cliente(datos: ClienteCreate) -> Cliente:
    cliente = Cliente(nombre=datos.nombre, apellido=datos.apellido, telefono=datos.telefono)
    conexion = None
    try:
        conexion = get_connection()
        cursor = conexion.cursor()
        try:
            cursor.execute(
                "INSERT INTO clientes (nombre, apellido, telefono) VALUES (%s, %s, %s)",
                (cliente.nombre, cliente.apellido, cliente.telefono),
            )
            conexion.commit()
            cliente.id = cursor.lastrowid
        finally:
            cursor.close()
    except mysql.connector.Error as exc:
        if exc.errno == errorcode.ER_DUP_ENTRY:
            raise TelefonoDuplicadoError(cliente.telefono) from exc
        logger.exception("Error de base de datos al registrar el cliente")
        raise ErrorBaseDatos(str(exc)) from exc
    finally:
        if conexion is not None and conexion.is_connected():
            conexion.close()
    return cliente
