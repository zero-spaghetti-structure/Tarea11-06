notas = { "Pedro": 5.5, "Maria": 6.2, "Juan": 4.8, "Ana": 7.0 }

def consulta_nota():
    nombre = input("\n Ingrese del alumno ('Salir para terminar):  ")

    if nombre.lower() == "Salir":
        return False
    
    if nombre in notas:
        notas = notas[nombre]
        print(f"La nota de {nombre} es {notas}")

        if notas >= 4.0:
            print("Aprobado")
        elif notas < 4.0:
            print("Reprobado")
        else:
            print("ERROR! Alumno no encontrado")          
    
    return True

def mostrar_consultador(crear_consultador):
    print("- - - Sistema de Consulta de Notas - - -")


crear_consultador = consulta_nota
mostrar_consultador(crear_consultador) 
    