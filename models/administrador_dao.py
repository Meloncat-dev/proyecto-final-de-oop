from sqlite3 import Cursor
from models.Administrador import Administrador
from models.database import Database

class Administrador_dao:
    @staticmethod
    def crear(administrador: Administrador) -> bool:
        conn = Database().get_connection()
        try:
            cursor: Cursor = conn.cursor()
            
            cursor.execute(
                "INSERT INTO administrador (nombre, email, contraseña) VALUES (?, ?, ?)",
                (administrador.nombre, administrador.email, administrador.contraseña)
            )
            conn.commit()
            administrador.id_administrador = cursor.lastrowid
            administrador.id = cursor.lastrowid
            return True
        except Exception as e:
            print(f"err:: no se pudo crear el administrador ::err = {e}")
            conn.rollback()
            return False
        finally:
            conn.close()
    
    @staticmethod
    def obtener_todos() -> list[Administrador]:
        conn = Database().get_connection()
        administradores: list[Administrador] = []
        
        try:
            cursor: Cursor = conn.cursor()
            cursor.execute(
                "SELECT nombre, email, contraseña, id_administrador FROM administrador"
            )
            filas = cursor.fetchall()
            for fila in filas:
                administradores.append(Administrador(fila['nombre'], fila['email'], fila['contraseña'], fila['id_administrador']))
        except Exception as e:
            print(f"err:: no se pudo obtener los administradores ::err = {e}")
        finally:
            conn.close()
        return administradores
    
    @staticmethod
    def obtener_por_id(id: int) -> Administrador | None:
        conn = Database().get_connection()
        admin: Administrador | None = None
        
        try:
            cursor: Cursor = conn.cursor()
            
            cursor.execute("SELECT nombre, email, contraseña, id_administrador FROM administrador WHERE id_administrador = ?", (id,))
            fila = cursor.fetchone()
            if fila:
                admin = Administrador(fila['nombre'], fila['email'], fila['contraseña'], fila['id_administrador'])
        except Exception as e:
            print(f"err:: no se pudo obtener el administrador ::err = {e}")
        finally:
            conn.close()
        return admin
    
    @staticmethod
    def actualizar(administrador: Administrador) -> bool:
        if administrador.id_administrador is None:
            return False
        
        conn = Database().get_connection()
        try:
            cursor: Cursor = conn.cursor()
            
            cursor.execute("""UPDATE administrador
            SET nombre = ?, email = ?, contraseña = ?
            WHERE id_administrador = ?
            """, (administrador.nombre, administrador.email, administrador.contraseña, administrador.id_administrador))
            conn.commit()
            return cursor.rowcount > 0
        except Exception as e:
            print(f"err:: no se pudo actualizar el administrador ::err = {e}")
            conn.rollback()
            return False
        finally:
            conn.close()
            
    @staticmethod
    def eliminar(id: int) -> bool:
        conn = Database().get_connection()
        
        try:
            cursor: Cursor = conn.cursor()
            cursor.execute("""
                DELETE FROM administrador
                WHERE id_administrador = ?
            """, (id, ))
            conn.commit()
            return cursor.rowcount > 0
        except Exception as e:
            print(f"err:: no se pudo eliminar el administrador ::err = {e}")
            conn.rollback()
            return False
        finally:
            conn.close()
        