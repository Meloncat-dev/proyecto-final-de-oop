class Destino:
    def __init__(self, nombre: str, precio: int, duracion: int, disponible: bool, fecha: str, id: int | None = None):
        self.id = id
        self.nombre = nombre
        self.precio = precio
        self.duracion = duracion
        self.disponible = disponible
        self.fecha = fecha