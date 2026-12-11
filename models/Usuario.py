import hashlib
import hmac
import re

class Usuario:
    
    ROLES: set[str] = {"Cliente", "Administrador"}
    MAILPROV = ["gmail.com", "outlook.com", "yahoo.com"]
    
    def __init__(self, nombre: str, email: str, rol: str, contra_hash: str, id: int | None = None):
        self.id = id
        self.nombre_usuario = nombre
        self.email = email
        self.rol = rol
        self.contra_hash = contra_hash
    
    @property
    def nombre_usuario(self) -> str:
        return self._nombre_usuario

    @nombre_usuario.setter
    def nombre_usuario(self, new: str) -> None:
        if not isinstance(new, str) or not new.strip():
            raise ValueError("el nombre de usuario no puede estar vacio")
        clean = new.strip().lower()

        if len(clean) < 3:
            raise ValueError("el nombre de usaurio deve ser de almenos 3 caracteres")
        if not re.match(r"^[a-zA-Z0-9_.-]+$", clean):
            raise ValueError("el nombre de usuario solo puede contener letras minusculas o mayusculas, numeros, puntos, guiones altos o bajos.")
        self._nombre_usuario = clean
    
    @property
    def email(self):
        return self._email
    
    @email.setter
    def email(self, new: str):
        
        if not isinstance(new, str) or not new.strip():
            raise ValueError("el email no puede estar vacio")
        
        part = new.strip().split("@")
        
        if len(part) != 2 or not part[0] or part[1].lower() not in self.MAILPROV:
            raise ValueError(f"el email no puede estar vacio y debe contener una de las siguientes {self.MAILPROV}")
        
        self._email = new.strip()
    
    @property
    def rol(self) -> str:
        return self._rol
    
    @rol.setter
    def rol(self, new: str) -> None:
        if not isinstance(new, str) or not new.strip():
            raise ValueError("el rol del usuario no puede estar vacio")
        
        clean_rol = new.strip().capitalize()
        
        if clean_rol not in self.ROLES:
            opciones = ", ".join(sorted(self.ROLES))
            raise ValueError(f"Rol '{new}' no valido. Opcioens permitidas: {opciones}.")
        
        self._rol = clean_rol
    
    @property
    def contra_hash(self) -> str:
        return self._contra_hash
        
    @contra_hash.setter
    def contra_hash(self, new: str) -> None:
        if not isinstance(new, str) or not new.strip():
            raise ValueError("el hash de la contraseña no puede estar vacio")
        
        clean = new.strip().lower()
        
        if len(clean) != 64 or not re.match(r"^[a-f0-9]{64}$", clean):
            raise ValueError("la contraseña debe almacenarse como un hash standar SHA-256 valido de 64 caracteres HEX")
        
        self._contra_hash = clean
    
    @staticmethod
    def encriptar_contra(r_pass: str) -> str:
        if not isinstance(r_pass, str) or not r_pass.strip():
            raise ValueError("la clave no puede estar vacia ni contener solo espacios")
        
        clean_pass = r_pass.strip()
        if len(clean_pass) < 4:
            raise ValueError("la contraseña debe tener almenos 4 caracteres")
        
        return hashlib.sha256(clean_pass.encode("utf-8")).hexdigest()
    
    @staticmethod
    def validar_credenciales_acceso(email: str, r_pass: str) -> tuple[bool, str]:
        if not isinstance(email, str) or not email.strip():
            return (False, "el campo 'Email' no puede estar vacio.")
        if not isinstance(r_pass, str) or not r_pass.strip():
            return (False, "el campo 'Clave no puede estar vacio")
        
        clean_email = email.strip()
        clean_pass = r_pass.strip()
        
        parts = clean_email.split("@")

        if len(parts) != 2 or not parts[0] or parts[1].lower() not in Usuario.MAILPROV:
            return (False, "correo electrónico inválido.")
        
        if len(clean_pass) < 4:
            return (False, "la clave debe tener al menos 4 caracteres.")
        
        return(True, "clave y email en formato valido")
    
    def verificar_credenciales(self, clave: str) -> bool:
        if not isinstance(clave, str) or not clave.strip():
            return False
        try:
            hash = self.encriptar_contra(clave)
            return hmac.compare_digest(self._contra_hash, hash)
        except ValueError:
            return False