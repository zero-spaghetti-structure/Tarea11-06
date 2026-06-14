notas = { "Pedro": 5.5, "Maria": 6.2, "Juan": 4.8, "Ana": 7.0 }

def buscar_alumno(nombre):
    if nombre in notas:
        nota = notas[nombre]
        print(f"La nota de {nombre} es {nota}")
        
        if nota >= 4.0:
            print("Estado: APROBADO ")
        else:
            print("Estado: REPROBADO ")
    else:
        print("Alumno no encontrado")


nombre_buscar = input("Ingrese el nombre del alumno: ")
buscar_alumno(nombre_buscar)
            
    