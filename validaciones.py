def validar_repeticion_nombre_usuario(lista_usuarios, nombre):
    # Iterar la lista de usuarios
    for usuario in lista_usuarios:
        # Si se encuentra el nombre, es que ya está siendo utilizado
        if usuario["nombre_usuario"] == nombre:
            return True
        # Si no se encuentra el nombre, es que el nombre está disponible
        elif usuario == lista_usuarios[len(lista_usuarios)-1]:
            return False