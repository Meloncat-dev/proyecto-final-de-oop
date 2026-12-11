from models.utils import leer_numero, confirmar
from models.Usuario import Usuario

class Auth_view:
    @staticmethod
    def mostrar_banner_signup(act_try: int, max_try: int) -> None:
        print("\n" + "|" + "-"*55 + "|")
        print("|" + " "*7 + "Echo Tech Solutions: Inicio Secion" + " "*14 + "|")
        print("|" + "-"*55 + "|")
        print(" "*8 + f"Intento {act_try}/{max_try}")
        print("*"*57)

    @staticmethod
    def pedir_credenciales() -> dict:
        email = input("Email: ").strip()
        password = input("Contraseña: ").strip()
        return {
            "email": email,
            "password": password
        }
    
    @staticmethod
    def mostrar_bienvenida(usuario: Usuario) -> None:
        print("\n" + "|" + "-"*65 + "|")
        print("|" + " "*4 + f"[ACCESO CONSEDIDO] Bienvenido/a, {usuario.nombre_usuario}" + " "*3 + "|")
        print("|" + " "*4 + f"Usuario: {usuario.username} | Rol: {usuario.rol}" + " "*26 + "|")
        print("|" + "-"*65 + "|")
    
    @staticmethod
    def formular_usuario_nuevo() -> dict:
        print("\n" + "-"*3 + "REGISTRAR USUARIO" + "-"*3)
        username = input("ingrese su nombre de usuario: ").strip()
        nombre_completo = input("ingrese su nombre real: ").strip()
        clave = input("ingrese una clave: ").strip()
        confirmacion = input("ingrese otra vez la clave: ").strip()
        
        print("---ROLES DISPONIBLES---")
        print("1. Administrador 2. Cliente(defecto)")
        opcion_rol = leer_numero("selecciona un rol(1 o 2)")
        mapa_roles = {1: "Administrador", 2: "Cliente"}
        rol = mapa_roles.get(opcion_rol, "")
        
        return {
            "username": username,
            "nombre completo": nombre_completo,
            "clave": clave,
            "confirmacion": confirmacion,
            "rol": rol
        }
    
    @staticmethod
    def msotrar_mensaje(msg: str) -> None:
        print(f"\n[AUTENTICACION]: {msg}")
        
    @staticmethod
    def mostrar_error(err: str) -> None:
        print(f"[ERROR DE CREDENCIALES]: {err}")