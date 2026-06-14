def solicitar_numeros(cantidad):
    numeros = []
    print(f"Ingrese {cantidad} números enteros:")
    for i in range(cantidad):
        numero = int(input(f"Número {i+1}: "))
        numeros.append(numero)
    return numeros

def encontrar_mayor(lista):
    mayor = lista[0]
    for numero in lista:
        if numero > mayor:
            mayor = numero
    return mayor

def encontrar_menor(lista):
    menor = lista[0]
    for numero in lista:
        if numero < menor:
            menor = numero
    return menor
