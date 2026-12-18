import sqlite3
from contextlib import closing
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
BACKEND_DIR = BASE_DIR.parent
ROOT_DIR = BACKEND_DIR.parent

DB_PATH = BACKEND_DIR / "money_transfer.db"
SCHEMA_PATH = ROOT_DIR / "schema.sql"


def get_connection():
    """Abre y configura una conexión a la base de datos SQLite"""
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON;")
    return connection


def init_db():
    """Crea las tablas desde schema.sql si la base de datos aún no existe"""
    if DB_PATH.exists():
        return

    schema_sql = SCHEMA_PATH.read_text(encoding="utf-8")

    with closing(get_connection()) as connection:
        with connection:
            connection.executescript(schema_sql)
