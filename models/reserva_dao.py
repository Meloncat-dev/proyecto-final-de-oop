import sqlite3
from sqlite3 import Cursor
from config.database import Database
from models.Reserva import Reserva

class ReservaDAO:
    @staticmethod
    def crear(reserva: Reserva) -> bool:
        conn = Database().get_connection()
        try:
            cursor: Cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO reserva (fecha, tipo_viaje, estado, precio_total, id_cliente) VALUES (?, ?, ?, ?, ?)",
                (reserva.fecha, reserva.tipo_viaje, reserva.estado, reserva.precio_total, reserva.cliente.id if reserva.cliente else None)
            )
            conn.commit()
            reserva.id = cursor.lastrowid
            return True
        except sqlite3.Error as e:
            print(f"Error al crear reserva en BD: {e}")
            return False
        finally:
            conn.close()

    @staticmethod
    def obtener_por_id(id_reserva: int) -> Reserva | None:
        conn = Database().get_connection()
        reserva = None
        try:
            cursor: Cursor = conn.cursor()
            cursor.execute(
                "SELECT id_reserva, fecha, tipo_viaje, estado, precio_total, id_cliente FROM reserva WHERE id_reserva = ?",
                (id_reserva,)
            )
            fila = cursor.fetchone()
            if fila:
                from models.Cliente import ClienteDAO  # Import here to avoid circular dependency
                cliente = ClienteDAO.obtener_por_id(fila["id_cliente"]) if fila["id_cliente"] else None
                reserva = Reserva(
                    fecha=fila["fecha"],
                    tipo=fila["tipo_viaje"],
                    estado=fila["estado"],
                    precio=fila["precio_total"],
                    cliente=cliente,
                    id=fila["id_reserva"]
                )
        except sqlite3.Error as e:
            print(f"Error al consultar reserva: {e}")
        finally:
            conn.close()
        return reserva

    