from models.Usuario import Usuario
from models.usuario_dao import UsuarioDAO
from view.Auth_view import Auth_view
from view.Main_view import Main_view

class Auth_controller:
    def __init__(self):
        self.view = Auth_view()
    
    def iniciar_secion(self):
        max_intentos = 2
        
        for intento in range(1, max_intentos + 1):
            self.view.mostrar_banner_signup(intento, max_intentos)
            credenciales = self.view.pedir_credenciales()
            email = credenciales["email"]
            clave = credenciales["password"]
            
            valid, msg = Usuario.validar_credenciales_acceso(email, clave)
            if not valid:
                self.view.mostrar_error(f"Validacion fallida: {msg}")
                continue
            
            usuariobd = UsuarioDAO.obtener_por_email(email)
            if usuariobd is not None and usuariobd.verificar_credenciales(clave):
                self.view.mostrar_bienvenida(usuariobd)
                return usuariobd
            
            self.view.mostrar_error("Credenciales incorrectas: contraseña incorrecta o usuario inexistente")
        self.view.mostrar_error(
            f"ah superado el limite de intentos ({max_intentos})"
            "Acceso bloqueado por seguridad"
        )
        return None
    