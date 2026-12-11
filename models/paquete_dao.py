import sqlite3
from sqlite3 import Cursor
from config.database import Database
from models.Paquete import Paquete

class PaqueteDAO:
    @staticmethod
    def crear(paquete: Paquete) -> bool:
        conn = Database().get_connection()
        try:
            cursor: Cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO paquete (nombre, precio_total, dura_total, fecha, precio_especial) VALUES (?, ?, ?, ?, ?)",
                (paquete.nombre, paquete.precio_total, paquete.duracion, paquete.fecha, paquete.precio_especial)
            )
            conn.commit()
            paquete.id = cursor.lastrowid
            return True
        except sqlite3.Error as e:
            print(f"Error al crear paquete en BD: {e}")
            return False
        finally:
            conn.close()

    @staticmethod
    def obtener_por_id(id_paquete: int) -> Paquete | None:  
        conn = Database().get_connection()
        paquete = None
        try:
            cursor: Cursor = conn.cursor()
            cursor.execute(
                "SELECT id_paquete, nombre, precio_total, dura_total, fecha, precio_especial FROM paquete WHERE id_paquete = ?",
                (id_paquete,)
            )
            fila = cursor.fetchone()
            if fila:
                paquete = Paquete(
                    nombre=fila["nombre"],
                    precio_total=fila["precio_total"],
                    dura_total=fila["dura_total"],
                    fecha=fila["fecha"],
                    precio_esp=fila["precio_especial"],
                    id=fila["id_paquete"]
                )
        except sqlite3.Error as e:
            print(f"Error al consultar paquete: {e}")
        finally:
            conn.close()
        return paquete