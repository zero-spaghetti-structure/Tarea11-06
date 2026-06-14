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

    nombre = input("Ingrese el nombre del alumno: ").strip().title()

    if nombre not in estudiantes:
        print(f"El estudiante '{nombre}' no existe")
        return
    
    nota = input(f"Ingrese la nota para {nombre} (1.0 - 7.0)")
    nota, valida = validar_notas(nota)

    if not valida:
        return
    
    estudiantes[nombre].append(nota)
    print(f"Nota {nota} agregada a {nombre}")
    print(f"Notas actuales: {estudiantes[nombre]}")


def mostrar_estudiantes():
    if not estudiantes:
        print("No hay estudiantes registrados")
        return
    
    print(f"LISTA DE ESTUDIANTES ({len(estudiantes)}):")
    for k, nombre in enumerate(estudiantes.keys(), 1):
        cant_notas = len(estudiantes[nombre])
        print(f"{k}. {nombre} ({cant_notas} nota{'s' if cant_notas != 1 else ''})") 
        
          
