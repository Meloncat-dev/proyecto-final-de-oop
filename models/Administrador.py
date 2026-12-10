from models.Usuario import Usuario

class Administrador(Usuario):
    def __init__(self, nombre: str, apellido: str, rol: str,id: int | None = None):
        self.id = id
        self.nombre = nombre
        self.apellido = apellido
        self.rol = rol