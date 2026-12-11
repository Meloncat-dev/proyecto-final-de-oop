import sqlite3
from sqlite3 import Cursor
from config.database import Database
from models.Destino import Destino

class DestinoDAO:
    @staticmethod
    def crear(destino: Destino) -> bool:
        conn = Database().get_connection()
        try:
            cursor: Cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO destino (nombre, precio, duracion, disponible, fecha ) VALUES (?, ?, ?, ?, ?)",
                (destino.nombre, destino.precio, destino.duracion, destino.disponible, destino.fecha)
            )
            conn.commit()
            destino.id_destino = cursor.lastrowid
            return True
        except sqlite3.Error as e:
            print(f"Error al crear destino en BD: {e}")
            return False
        finally:
            conn.close()

    @staticmethod
    def obtener_por_id(id_destino: int) -> Destino | None:
        conn = Database().get_connection()
        destino = None
        try:
            cursor: Cursor = conn.cursor()
            cursor.execute(
                "SELECT id_destino, nombre, descripcion, precio, dura_total, disponible, fecha FROM destino WHERE id_destino = ?",
                (id_destino,)
            )
            fila = cursor.fetchone()
            if fila:
                destino = Destino(
                    nombre=fila["nombre"],
                    descripcion=fila["descripcion"],
                    precio=fila["precio"],
                    duracion=fila["dura_total"],
                    disponible=fila["disponible"],
                    fecha=fila["fecha"],
                    id_destino=fila["id_destino"]
                )
        except sqlite3.Error as e:
            print(f"Error al consultar destino: {e}")
        finally:
            conn.close()
        return destino

    