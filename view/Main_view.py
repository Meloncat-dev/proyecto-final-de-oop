from models.utils import leer_numero

class Main_view:
    @staticmethod
    def base_menu() -> int:
        print("\n" + "#"*7 + "VIAJES AVENTURA" + "#"*7)
        print("1.- Consultar destinos")
        print("2.- Consultar paquetes")
        print("3.- Registrarse")
        print("4.- Iniciar Secion")
        print("5.- Salir")
        
        return leer_numero("ingrese una opcion: ")
        
    @staticmethod
    def user_menu() -> int:
        print("\n" + "#"*7 + "VIAJES AVENTURA" + "#"*7)
        print("1.- Consultar destinos y paquetes")
        print("2.- Hacer reservacion")
        print("3.- Ver reservaciones")
        print("4.- Cerrar Secion")
        
        return leer_numero("elija una opcion: ")
    
    @staticmethod
    def admin_menu() -> int:
        print("\n" + "#"*7 + "VIAJES AVENTURA" + "#"*7)
        print("1.- Administrar destinos")
        print("2.- Administrar paquetes")
        print("3.- Asignar fechas de viaje")
        print("4.- Consultar reservas")
        print("5.- Cerrar Secion")
        
        return leer_numero("elija una opcion: ")