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

numeros = solicitar_numeros(8)

mayor = encontrar_mayor(numeros)
menor = encontrar_menor(numeros)

print(f"\nLista: {numeros}")
print(f"Número mayor: {mayor}")
print(f"Número menor: {menor}")
print(f"Cantidad de elementos: {len(numeros)}")