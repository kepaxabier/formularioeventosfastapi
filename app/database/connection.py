import mysql.connector
from mysql.connector.connection import MySQLConnection

from app import config


def get_connection() -> MySQLConnection:
    return mysql.connector.connect(
        host=config.DB_HOST,
        port=config.DB_PORT,
        user=config.DB_USER,
        password=config.DB_PASSWORD,
        database=config.DB_NAME,
        connection_timeout=5,
    )
