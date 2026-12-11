import sqlite3
from sqlite3 import Cursor
from config.database import Database
from models.Usuario import Usuario

class UsuarioDAO:
    @staticmethod
    def crear(usuario: Usuario) -> bool:
        conn = Database().get_connection()
        try:
            cursor: Cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO usuario (nombre, email) VALUES (?,?)",
                (usuario.nombre, usuario.email)
            )
            conn.commit()
            usuario.id = cursor.lastrowid
            return True
        except sqlite3.Error as e:
            print(f"Error al crear usuario en BD: {e}")
            return False
        finally:
            conn.close()

    @staticmethod
    def obtener_por_id(id_usuario: int) -> Usuario | None:
        conn = Database().get_connection()
        usuario = None
        try:
            cursor: Cursor = conn.cursor()
            cursor.execute(
                "SELECT id_usuario, nombre, email, password FROM usuario WHERE id_usuario = ?",
                (id_usuario,)
            )
            fila = cursor.fetchone()
            if fila:
                usuario = Usuario(
                    nombre=fila["nombre"],
                    email=fila["email"],
                    id=fila["id_usuario"]
                )
        except sqlite3.Error as e:
            print(f"Error al consultar usuario: {e}")
        finally:
            conn.close()
        return usuario