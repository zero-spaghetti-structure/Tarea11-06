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

def calcular_promedio(notas):
    if not notas:
        return False
    return sum(notas) / len(notas)

def mostrar_promedio():
    if not estudiantes:
        print("No hay alumnos registrados")
        return

    nombre = input("Ingrese el nombre del alumno: ").strip().title()

    if nombre not in estudiantes:
        print(f"El estudiante {nombre} no existe")
        return
    
    notas = estudiantes[nombre]

    if not notas:
        print(f"{nombre} no tiene notas registradas aun")
        return
    
    promedio = calcular_promedio(notas)
    print(f"{nombre} -> promedio: {promedio:.2f}")
    print(f"Notas: {notas}")
    print(f"Cantidad de notas: {len(notas)}")



def mostrar_promedio():
    if not estudiantes:
        print("No hay alumnos")
        return

    nombre = input("Ingrese el nombre del alumno: ").strip().title()
    if nombre not in estudiantes:
        print(f"El estudiante {nombre} no existe")
        return

    notas = estudiantes(nombre)

    if not notas:
        print(f"{nombre} no tiene notas registras aun")
        return

    promedio = calcular_promedio(notas)
    print(f"{nombre} -> Promedio: {promedio:.2f}")
    print(f"Notas: {notas}")
    print(f"Cantidad de notas: {len(notas)}")


def mostrar_todos_promedios():
    if not estudiantes:
        print("No hay alumnos registrados aun")
        return
    

    print("Todos los promedios: ")
    promedio = []

    for nombre, notas in estudiantes.keys():
        if notas:
            promedio = calcular_promedio(notas)
            promedio.append((nombre, promedio))
            print(f"{nombre:<15} -> {promedio:.2f}")
        else:
            promedio.append((nombre, 0))
            print(f"{nombre:<15} -> Sin notas")


def mostrar_mejor_y_peor():
    if not estudiantes:
        print("No hay estudiante resgistrados")
        return
    
mejor_estudiante = ""
peor_estudiante = ""
mejor_promedio = -1
peor_promedio = 8

print("Analisis de promedios")
for nombre, notas in estudiantes.key():
        if not notas:
            print(f"{nombre}: Sin notas registradas")
            continue

suma = 0 
for nota in notas:
        suma += nota
promedio = suma / len(notas)

print(f"{nombre} - {promedio:.2f}")
print(f"Notas: {notas}")

if promedio > mejor_promedio:
        mejor_promedio = promedio
        mejor_estudiante = nombre

print("RESULTADOS FINALES")


if mejor_estudiante:
    print(f"Mejor estudiante: {mejor_estudiante} con promedio {mejor_promedio:.2f}")
else:
    print("No hay estudiantes con notas")
    
if peor_estudiante:
        print(f"Peor estudiante: {peor_estudiante} con promedio {peor_promedio:.2f}")
