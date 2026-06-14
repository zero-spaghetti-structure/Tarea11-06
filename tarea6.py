estudiantes = []

while True:
    print("SISTEMA DE ESTUDIANTES")
    print("1. Agregar estudiante")
    print("2. Buscar estudiante")
    print("3. Eliminar estudiante")
    print("4. Mostrar todos")
    print("5. Salir")
    
    opcion = input("Escoga una opcion (1-5): ")
    
    if opcion == "1":
        nombre = input("Nombre del estudiante: ")
        estudiantes.append(nombre)
        print(f"{nombre} agregado")
    elif opcion == "2":
        nombre = input("Nombre a buscar: ")
        if nombre in estudiantes:
            print(f"{nombre} está registrado")
        else:
            print(f"{nombre} no encontrado")
    elif opcion == "3":
        nombre = input("Nombre a eliminar: ")
        if nombre in estudiantes:
            confirmar = input(f"¿Seguro que desea eliminar a {nombre}? (s/n): ")
            if confirmar.lower() == "s":
                estudiantes.remove(nombre)
                print(f"{nombre} eliminado")
            else:
                print("Eliminación cancelada")
        else:
            print(f"{nombre} no encontrado")