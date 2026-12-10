from models.Cliente import Cliente

class Reserva:
    def __init__(self, fecha: str, tipo: str, estado: str, precio: int, cliente: Cliente | None = None, id: int | None = None):
        self.id = id
        self.cliente = cliente
        self.fecha = fecha
        self.tipo_viaje = tipo
        self.estado = estado
        self.precio_total = precio