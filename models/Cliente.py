from models.Usuario import Usuario

class Cliente(Usuario):
    def __init__(self, nombre: str, apellido: str, rut: str, telefono: str, id: int | None = None):
        self.id = id
        self.nombre = nombre
        self.apellido = apellido
        self.rut = rut
        self.telefono = telefono
        
    @property
    def nombre(self) -> str:
        return self._nombre
    
    @nombre.setter
    def nombre(self, new: str) -> None:
        if not isinstance(new, str) or len(new.strip()) < 3:
            raise ValueError("el nombre no puede estar vacio y debe tener almenos 3 caracteres")
        
        self._nombre = new.strip().title()
    
    @property
    def apellido(self) -> str:
        return self._apellido
    
    @apellido.setter
    def apellido(self, new: str) -> None:
        if not isinstance(new, str) or len(new.strip()) < 4:
            raise ValueError("el apellido no puede estar vacio y debe tener minimo 4 caracteres")
        
        self._apellido = new.strip().title()
    
    @property
    def rut(self) -> str:
        return self._rut
    
    @rut.setter
    def rut(self, new: str) -> None:
        if not isinstance(new, str) or len(new.strip()) < 10:
            raise ValueError("el rut no puede estar vacio y debe tener almenos 10 caracteres")
        
        self._rut = new.strip().upper()
    
    @property
    def telefono(self) -> str:
        return self._telefono
    
    @telefono.setter
    def telefono(self, new: str) -> None:
        if not isinstance(new, str) or len(new.strip()) < 12 or "+56" in new:
            raise ValueError("el telefono no puede estar vacio y debe tener almenos 12 caracteres y contener el prefijo +56")
    
    def __str__(self):
        return (
            f"Nombre: {self.nombre}\n"
            f"Apellido: {self.apellido}\n"
            f"RUT: {self.rut}\n"
            f"Telefono: {self.telefono}\n"
            f"ID: {self.id}"
        )