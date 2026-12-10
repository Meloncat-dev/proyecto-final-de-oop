class Paquete:
    def __init__(self, nombre: str, precio_total: int, dura_total: int, fecha: str, precio_esp: int, id: int | None = None):
        self.id = id
        self.nombre = nombre
        self.precio_total = precio_total
        self.duracion = dura_total
        self.fecha = fecha
        self.precio_especial = precio_esp