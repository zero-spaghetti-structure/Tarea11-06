def solicitar_numeros(cantidad):
    numeros = []
    print(f"Ingresem{cantidad} números: ")
    for i in range(cantidad):
        numero = int(input(f"Número {i+1}: "))
        numeros.append(numero)
    return numeros

def mostrar_resultados(numeros):
    print(f"Lista: {numeros}")
    print(f"Suma: {sum(numeros)}")
    print(f"Promedio: {sum(numeros) / len(numeros)}")

    lista_numeros = solicitar_numeros(5)
    mostrar_resultados(lista_numeros)    