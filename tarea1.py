def crear_agenda():

    agenda = {}

    for i in range(3):
        nombre = input(f"Ingrese el nombre de la persona {i+1}: ").strip().title()
        numero = int(input(f"Ingrese el número de teléfono de {nombre}: "))
        agenda[nombre] = numero

    return agenda



def mostrar_agenda(agenda):
    print("\n- - - Agenda completa - - -")
    for nombre in agenda.keys():
        print(f"{nombre}: {agenda[nombre]}")

mi_agenda = crear_agenda()
mostrar_agenda(mi_agenda)        
