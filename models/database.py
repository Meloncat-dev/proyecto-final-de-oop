import sqlite3
from pathlib import Path


class Database:
    DB_PATH = str(Path(__file__).resolve().parent.parent / "salado.db")

    @classmethod
    def get_connection(cls) -> sqlite3.Connection:
        conn = sqlite3.connect(cls.DB_PATH)
        conn.row_factory = sqlite3.Row
        cls._create_tables(conn)
        return conn

    @classmethod
    def _create_tables(cls, conn: sqlite3.Connection) -> None:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS administrador (
                id_administrador INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE,
                contraseña TEXT NOT NULL
            )
            """
        )
        conn.commit()
