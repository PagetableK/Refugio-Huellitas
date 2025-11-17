# Función para iniciar sesión (funciona para administradores y usuarios)
def iniciar_sesion(lista_usuarios):
    
    print("\n")
    print(" 👨‍💻 Inicio de sesión 💻👩 ".center(75, '▬'))

    while True:
        nombre_u = input("Ingrese su nombre de usuario (o digite 'salir' para volver): ").strip()

        if nombre_u.lower() == "salir":
            break
        else:
            clave = input("Ingrese su contraseña: ").strip()

            for usuario in lista_usuarios:
                if usuario["nombre_usuario"] == nombre_u and usuario["clave"] == clave:
                    
                    print(f"\nEs un gusto saludarle de nuevo, {usuario["nombre_usuario"]} 👋!")
                    
                    if usuario["nivel"] == 1:
                        return 1
                    else:
                        return 0
                elif usuario == lista_usuarios[len(lista_usuarios)-1]:
                    print("Nombre de usuario o contraseña incorrecto.\nIntente de nuevo\n")