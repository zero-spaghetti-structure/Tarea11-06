def agenda():

    agenda = {}

for i in range(3):
    nombre = input(f"Ingrese el nombre de la persona {i+1}: ")
    numero = input(f"Ingrese el número de teléfono de {nombre}: ")

    agenda[nombre] = numero
