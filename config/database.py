import sqlite3

class Database:
    
    _instance = None
    _db_path = "empresa.db"
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(Database, cls).__new__(cls)
        return cls._instance
    
    def get_connection(self):
        conn = sqlite3.connect(self._db_path)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = on")
        return conn

    def init_db(self) -> None:
        conn = self.get_connection()
        try:
            cursor: sqlite3.Cursor = conn.cursor()          
            # Tabla cliente
            
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS cliente (
                    id_cliente INTEGER PRIMARY KEY AUTOINCREMENT,
                    nombre TEXT NOT NULL,
                    apellido TEXT NOT NULL,
                    rut TEXT NOT NULL UNIQUE,
                    telefono TEXT NOT NULL UNIQUE
                )
            """)
            
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS administrador (
                    id_administrador INTEGER PRIMARY KEY AUTOINCREMENT,
                    nombre TEXT NOT NULL,
                    apellido TEXT NOT NULL
                )
            """)
            
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS reserva (
                    id_reserva INTEGER PRIMARY KEY AUTOINCREMENT,
                    id_cliente INTEGER NOT NULL,
                    fecha TEXT NOT NULL,
                    tipo_viaje TEXT NOT NULL,
                    estado TEXT NOT NULL,
                    precio INTEGER NOT NULL,
                    
                    FOREIGN KEY (id_cliente) REFERENCES cliente (id_cliente)
                )
            """)
            
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS destino (
                    id_destino INTEGER PRIMARY KEY AUTOINCREMENT,
                    nombre TEXT NOT NULL,
                    precio INTEGER NOT NULL,
                    duracion INTEGER NOT NULL,
                    disponible TEXT NOT NULL,
                    fecha TEXT NOT NULL
                )
            """)
            
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS paquete (
                    id_paquete INTEGER PRIMARY KEY AUTOINCREMENT,
                    nombre TEXT NOT NULL UNIQUE,
                    precio_total INTEGER NOT NULL,
                    duracion_total INTEGER,
                    fecha TEXT NOT NULL,
                    precio_esp INTEGER
                )
            """)
            
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS asignacion_destino (
                    id_asignacion_destino INTEGER PRIMARY KEY AUTOINCREMENT,
                    id_paquete INTEGER NOT NULL,
                    id_destino INTEGER NOT NULL,
                    
                    FOREIGN KEY (id_paquete) REFERENCES paquete (id_paquete),
                    FOREIGN KEY (id_destino) REFERENCES destino (id_destino)
                )
            """)
            
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS usuario (
                    id_usuario INTEGER PRIMARY KEY AUTOINCREMENT,
                    nombre TEXT NOT NULL,
                    email TEXT NOT NULL UNIQUE,
                    rol TEXT NOT NULL,
                    clave_hash TEXT NOT NULL
                )
            """)
            
            conn.commit()
        except sqlite3.Error as e:
            print(f"Error al inicializar la base de datos: {e}")
            conn.rollback()
            raise
        finally:
            conn.close()

if __name__ == "__main__":
    try:
        db = Database()
        db.init_db()
        print("Base de datos inicializada correctamente.")
    except sqlite3.Error as e:
        print(f"ERROR: {e}")
