# Menú principal de administrador
def menu_admin():
    while True:
        print("\n")
        print(" 📋 Menú de opciones 📋 ".center(75, '▬'))
        # Menú de administradores
        opcion = input("""
1. Agregar un animal
2. Actualizar un animal
3. Eliminar un animal
4. Ver animales
5. Agregar un administrador
6. Cerrar sesión
\nSelección: """)
        # Agregar un animal
        if opcion == "1":
            pass
        # Actualizar un animal
        elif opcion == "2":
            pass
        # Eliminar un animal
        elif opcion == "3":
            pass
        # Ver animales
        elif opcion == "4":
            pass
        # Agregar otro admin
        elif opcion == "5":
            pass
        # Cerrar sesión
        elif opcion == "6":
            break
        # Opción no válida
        else:
            print("Opción inválida.")
