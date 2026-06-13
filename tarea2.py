notas = { "Pedro": 5.5, "Maria": 6.2, "Juan": 4.8, "Ana": 7.0 }

def consulta_nota():
    nombre = input("\n Ingrese del alumno ('Salir para terminar):  ")

    if nombre.lower() == "Salir":
        return False

        