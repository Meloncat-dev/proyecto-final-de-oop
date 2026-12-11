import sqlite3
from sqlite3 import Cursor
from config.database import Database
from models.Cliente import Cliente

class ClienteDAO:

    @staticmethod
    def crear(cliente: Cliente) -> bool:
        conn = Database().get_connection()
        try:
            cursor: Cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO cliente (nombre, email, telefono) VALUES (?, ?, ?)",
                (cliente.nombre, cliente.email, cliente.telefono)
            )
            conn.commit()
            cliente.id_cliente = cursor.lastrowid
            return True
        except sqlite3.IntegrityError:
            print(f"Error: El nombre de usuario '{cliente.nombre}' ya se encuentra registrado.")
            return False
        except sqlite3.Error as e:
            print(f"Error al crear cliente en BD: {e}")
            return False
        finally:
            conn.close()

    @staticmethod
    def obtener_por_username(username: str) -> Cliente | None:
        if not isinstance(username, str) or not username.strip():
            return None
        conn = Database().get_connection()
        cliente = None
        try:
            cursor: Cursor = conn.cursor()
            cursor.execute(
                "SELECT id_cliente, nombre, email, telefono FROM cliente WHERE nombre = ?",
                (username.strip().lower(),)
            )
            fila = cursor.fetchone()
            if fila:
                cliente = Cliente(
                    nombre=fila["nombre"],
                    email=fila["email"],
                    telefono=fila["telefono"],
                    id_cliente=fila["id_cliente"]
                )
        except sqlite3.Error as e:
            print(f"Error al consultar cliente: {e}")
        finally:
            conn.close()
        return cliente

    @staticmethod
    def obtener_por_id(id_cliente: int) -> Cliente | None:
        conn = Database().get_connection()
        cliente = None
        try:
            cursor: Cursor = conn.cursor()
            cursor.execute(
                "SELECT id_cliente, nombre, email, telefono FROM cliente WHERE id_cliente = ?",
                (id_cliente,)
            )
            fila = cursor.fetchone()
            if fila:
                cliente = Cliente(
                    nombre=fila["nombre"],
                    email=fila["email"],
                    telefono=fila["telefono"],
                    id_cliente=fila["id_cliente"]
                )
        except sqlite3.Error as e:
            print(f"Error al obtener cliente por ID: {e}")
        finally:
            conn.close()
        return cliente      

    @staticmethod
    def obtener_por_id(id_cliente: int) -> Cliente | None:
        conn = Database().get_connection()
        cliente = None
        try:
            cursor: Cursor = conn.cursor()
            cursor.execute(
                "SELECT id_cliente, nombre, email, telefono FROM cliente WHERE id_cliente = ?",
                (id_cliente,)
            )
            fila = cursor.fetchone()
            if fila:
                cliente = Cliente(
                    nombre=fila["nombre"],
                    email=fila["email"],
                    telefono=fila["telefono"],
                    id_cliente=fila["id_cliente"]
                )
        except sqlite3.Error as e:
            print(f"Error al consultar cliente: {e}")
        finally:
                conn.close()
                return cliente

    @staticmethod
    def obtener_por_id(id_cliente: int) -> Cliente | None:
        conn = Database().get_connection()
        cliente = None
        try:
            cursor: Cursor = conn.cursor()
            cursor.execute(
                "SELECT id_cliente, nombre, email, telefono FROM cliente WHERE id_cliente = ?",
                (id_cliente,)
            )
            fila = cursor.fetchone()
            if fila:
                cliente = Cliente(
                    nombre=fila["nombre"],
                    email=fila["email"],
                    telefono=fila["telefono"],
                    id_cliente=fila["id_cliente"]
                )
        except sqlite3.Error as e:
            print(f"Error al obtener cliente por ID: {e}")
        finally:
            conn.close()
        return cliente

    @staticmethod
    def obtener_todos() -> list[Cliente]:
        conn = Database().get_connection()
        clientes: list[Cliente] = []
        try:
            cursor: Cursor = conn.cursor()
            cursor.execute(
                "SELECT id_cliente, nombre, email, telefono FROM cliente ORDER BY id_cliente ASC"
            )
            for fila in cursor.fetchall():
                clientes.append(
                    Cliente(
                        nombre=fila["nombre"],
                        email=fila["email"],
                        telefono=fila["telefono"],
                        id_cliente=fila["id_cliente"]
                    )
                )
        except sqlite3.Error as e:
            print(f"Error al listar clientes: {e}")
        finally:
            conn.close()
        return clientes

    @staticmethod
    def eliminar(id_cliente: int) -> bool:
        conn = Database().get_connection()
        try:
            cursor: Cursor = conn.cursor()
            cursor.execute("DELETE FROM cliente WHERE id_cliente = ?", (id_cliente,))
            conn.commit()
            return cursor.rowcount > 0
        except sqlite3.Error as e:
            print(f"Error al eliminar cliente: {e}")
            return False
        finally:
            conn.close()

    @classmethod
    def inicializar_admin_por_defecto(cls) -> None:
        clientes_existentes = cls.obtener_todos()
        if not clientes_existentes:
            try:
                hash_inicial = Cliente.encriptar_credencial(Settings.ADMIN_INITIAL_CLAVE)
                admin_default = Cliente(
                    nombre="Administrador Del Sistema",
                    email=Settings.ADMIN_INITIAL_EMAIL,
                    telefono=None,
                    id_cliente=None
                )
                )
                cls.crear(admin_default)
            except ValueError as e:
                print(f"Error al inicializar el usuario administrador por defecto: {e}")