from models.Usuario import Usuario


class Administrador(Usuario):
    def __init__(
        self,
        nombre: str,
        email: str,
        contraseña: str,
        id_administrador: int | None = None,
    ):
        super().__init__(nombre, email)
        self.nombre = nombre
        self.email = email
        self.contraseña = contraseña
        self.id_administrador = id_administrador