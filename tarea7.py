estudiantes = {}
def mostrar_menu():
 while True:
    print("1. Agregar estudiante")
    print("2. Agregar nota")
    print("3. Mostrar estudiantes")
    print("4. Mostrar promedio")
    print("5. Mostrar todos los promedios")
    print("6. Salir")


def validar_notas(nota):
    try:
        nota = float(nota)
        if 1.0 <= nota <= 7.0:
            return nota, True
        else:
            print("ERROR! La nota debe estar entre 1.0 y 7.0")
            return None, False
    except ValueError:
        print("ERROR! La nota debe estar entre 1.0 y 7.0")
        return None, False


def agregar_estudiantes():
    nombre = input("Ingrese el nombre del estudiante: ").strip().title()
    if nombre == "":
        print("El nombre no puede estar vacio")
        return
    
    if nombre in estudiantes:
        print(f"El estudiante '{nombre}' ya esta agregado")
        return
    
    estudiantes[nombre] = []
    print(f"El estudiante '{nombre}' agregado exitosamente")

def agregar_notas():
    if not estudiantes:
        print("No hay alumnos registrados, agregue un alumno primero")
        return

    nombre_notas = input("Ingrese el nombre del alumno: ").strip().title()

    if nombre_notas not in estudiantes:
        print(f"El estudiante '{nombre_notas}' no existe")
        return
    
    nota = input(f"Ingrese la nota para {nombre_notas} (1.0 - 7.0)")
    nota, valida = validar_notas(nota)

    if not valida:
        return
    
    estudiantes[nombre_notas].append(nota)
    print(f"Nota {nota} agregada a {nombre_notas}")
    print(f"Notas actuales: {estudiantes[nombre_notas]}")


def mostrar_estudiantes():
    if not estudiantes:
        print("No hay estudiantes registrados")
        return
    
    print(f"LISTA DE ESTUDIANTES ({len(estudiantes)}):")
    for k, nombre in enumerate(estudiantes.keys(), 1):
        cant_notas = len(estudiantes[nombre])
        print(f"{k}. {nombre} ({cant_notas} nota{'s' if cant_notas != 1 else ''})") 

def calcular_promedio(notas):
    if not notas:
        return False
    return sum(notas) / len(notas)

def mostrar_promedio():
    if not estudiantes:
        print("No hay alumnos registrados")
        return

    nombre_promedio = input("Ingrese el nombre del alumno: ").strip().title()

    if nombre_promedio not in estudiantes:
        print(f"El estudiante {nombre_promedio} no existe")
        return
    
    notas = estudiantes[nombre_promedio]

    if not notas:
        print(f"{nombre_promedio} no tiene notas registradas aun")
        return
    
    promedio = calcular_promedio(notas)
    print(f"{nombre_promedio} -> promedio: {promedio:.2f}")
    print(f"Notas: {notas}")
    print(f"Cantidad de notas: {len(notas)}")
    