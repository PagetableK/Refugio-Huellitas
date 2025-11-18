from login import iniciar_sesion
from registro import registrar_usuario
from admin import menu_admin
from usuario import menu_usuario

lista_usuarios = []
opcion = ""

def menu():
        
    print("\n")
    print(" Refugio de mascotas: Huellitas 🐾 ".center(75, '▬'))
    
    while True:
        if len(lista_usuarios) == 0:
            input("No se ha detectado ningún usuario registrado.\nComenzando proceso de primer usuario...\nPresione Enter para continuar")
            registrar_usuario(lista_usuarios, True)
        else:
            print("\n")
            print(" 📋 Menú de opciones 📋 ".center(75, '▬'))
            opcion = input("""
1. Iniciar sesión
2. Registrarse
3. Salir\nSelección: """).strip()
            
            if opcion == "1":
                # Recuperar el nivel del inicio de sesión
                nivel = iniciar_sesion(lista_usuarios)

                if nivel == "1":
                    menu_admin()
                elif nivel == "0":
                    menu_usuario()
                else:
                    pass
            elif opcion == "2":
                registrar_usuario(lista_usuarios)
            elif opcion == "3":
                break
            else:
                print("Opción inválida.")
    
    print("Gracias por usar nuestro sistema <3")

menu()
