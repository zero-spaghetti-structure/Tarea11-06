def mostrar_inventario(inventario):
    print("PRODUCTOS DISPONIBLES")
    for producto, stock in inventario.items():
        print(f"  {producto:<15} {stock:>5} unidades")
    print("="*40)

def realizar_venta(inventario):
    producto = input(" Producto a vender: ")
    
    if producto not in inventario:
        print(f" '{producto}' no existe en el inventario")
        return False
    
    try:
        cantidad = int(input(f" Cantidad de {producto}: "))
        
        if cantidad <= 0:
            print(" La cantidad debe ser positiva")
            return False
        
        if cantidad > inventario[producto]:
            print(f" Stock insuficiente. Disponible: {inventario[producto]}")
            return False
        
        inventario[producto] -= cantidad
        print(f"\ Venta exitosa! {cantidad} {producto}(s) vendidos")
        print(f" Stock actual de {producto}: {inventario[producto]} unidades")
        return True
        
    except ValueError:
        print(" Ingrese un número válido")
        return False


inventario = { "Laptop": 10, "Mouse": 25, "Teclado": 15}


print("=== SISTEMA DE VENTAS ===")

while True:
    mostrar_inventario(inventario)
    realizar_venta(inventario)

    avanzar = input("Desea realizar otra venta? (s/n): ").lower().strip()
    if avanzar != "s":
        break

print(" === Inventario final ===")
mostrar_inventario(inventario)
print("Gracias por usar el sistema")    