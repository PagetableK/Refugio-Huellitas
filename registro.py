from validaciones import validar_repeticion_nombre_usuario

def registrar_usuario(lista_usuarios, admin = False):
    # Registro de administradores
    if admin:
        # Registro del primer administrador
        if len(lista_usuarios) == 0:
            print("\n")
            print(" Proceso de creación del 1️⃣  primer administrador 1️⃣  ".center(79, '▬'))
            while True:
                n_usuario = input("Ingrese su nombre de usuario: ").strip()
                clave = input("Ingrese su contraseña: ").strip()
                c_clave = input("Confirme la contraseña: ").strip()

                if n_usuario == "":
                    print("\nAsegúrese de ingresar su nombre de usuario.\nIntente de nuevo\n")
                elif clave == "":
                    print("\nAsegúrese de ingresar una contraseña.\nIntente de nuevo\n")
                elif clave != c_clave:
                    print("Las contraseñas no coinciden.\nIntente de nuevo\n")
                elif len(clave) < 8:
                    print("La contraseña es demasiado corta.\nIngrese un mínimo de 8 caracteres\n")
                else:
                    lista_usuarios.append({"nombre_usuario": n_usuario, "clave": clave, "nivel": 1})
                    input(f"Su usuario ha sido agregado.\n\nBienvenido al sistema {n_usuario}!\nPresione enter para continuar")
                    break
        # Registro de un administrador (administrador agregando administrador)
        else:
            pass
    # Registro de usuario normal
    else:
        print("\n")
        print(" Registro de usuario ".center(79, '▬'))

        while True:
            n_usuario = input("Ingrese su nombre de usuario (o digite 'salir' para volver): ").strip()

            if n_usuario.lower() == "salir":
                break
            else:
                clave = input("Ingrese su contraseña: ").strip()
                c_clave = input("Confirme su contraseña: ").strip()
                if n_usuario == "":
                    print("\nAsegúrese de ingresar su nombre de usuario.\nIntente de nuevo\n")
                elif clave == "":
                    print("\nAsegúrese de ingresar una contraseña.\nIntente de nuevo\n")
                elif validar_repeticion_nombre_usuario(lista_usuarios, n_usuario):
                    print("\nEl nombre de usuario ya está siendo utilizado.\nSeleccione otro nombre de usuario\n")
                elif clave != c_clave:
                    print("\nLas contraseñas no coinciden.\nIntente de nuevo\n")
                elif len(clave) < 8:
                    print("\nLa contraseña es demasiado corta.\nIngrese un mínimo de 8 caracteres\n")
                else:
                    lista_usuarios.append({"nombre_usuario": n_usuario, "clave": clave, "nivel": 0})
                    input(f"Su usuario ha sido agregado.\n\nBienvenido al sistema {n_usuario}!\nPresione enter para continuar")
                    break