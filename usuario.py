# Menú principal de usuario
def menu_usuario():
    while True:
        print("\n")
        print(" 📋 Menú de opciones 📋 ".center(75, '▬'))
        # Menú de administradores
        opcion = input("""
1. Ver animales
2. Adoptar un animal
3. Cerrar sesión
\nSelección: """)
        # Ver animales
        if opcion == "1":
            pass
        # Adoptar un animal
        elif opcion == "2":
            pass
        # Cerrar sesión
        elif opcion == "3":
            break
        # Opción no válida
        else:
            print("Opción inválida.")
