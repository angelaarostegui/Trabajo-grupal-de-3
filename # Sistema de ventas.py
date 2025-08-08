1# Sistema de ventas 
clientes = []
empleados = []
proveedores = []
productos = [
    {"id": 1, "nombre": "Pollo", "categoria": "Carnes", "precio": 15},
    {"id": 2, "nombre": "Camisa", "categoria": "Ropa", "precio": 30},
    {"id": 3, "nombre": "Pescado", "categoria": "Pescado", "precio": 20},
    {"id": 4, "nombre": "Gaseosa", "categoria": "Bebidas", "precio": 10},
    {"id": 5, "nombre": "Manzana", "categoria": "Frutas", "precio": 5}
]
ventas = []

def registrar_cliente():
    nombre = input("Nombre del cliente: ")
    dni = input("DNI del cliente: ")
    clientes.append({"nombre": nombre, "dni": dni})
    return clientes[-1]

def registrar_empleado():
    nombre = input("Nombre del empleado: ")
    empleados.append({"nombre": nombre})
    return empleados[-1]

def registrar_proveedor():
    nombre = input("Nombre del proveedor: ")
    categoria = input("Categoría que abastece: ")
    proveedores.append({"nombre": nombre, "categoria": categoria})
    return proveedores[-1]

def mostrar_productos():
    print("\n--- Lista de productos disponibles ---")
    for p in productos:
        print(f"{p['id']}. {p['nombre']} ({p['categoria']}) - S/ {p['precio']}")

def realizar_venta():
    cliente = registrar_cliente()
    empleado = registrar_empleado()
    carrito = []
    total = 0

    while True:
        mostrar_productos()
        opcion = input("Ingrese ID del producto a agregar (0 para finalizar): ")
        if opcion == "0":
            break

        producto = next((p for p in productos if str(p['id']) == opcion), None)
        if producto:
            cantidad = int(input(f"Cantidad de {producto['nombre']}: "))
            subtotal = producto['precio'] * cantidad
            carrito.append({"producto": producto, "cantidad": cantidad, "subtotal": subtotal})
            total += subtotal
        else:
            print("Producto no encontrado.")

    venta = {
        "cliente": cliente,
        "empleado": empleado,
        "carrito": carrito,
        "total": total
    }
    ventas.append(venta)
    imprimir_boleta(venta)

def imprimir_boleta(venta):
    print("\n========= BOLETA DE VENTA =========")
    print(f"Cliente: {venta['cliente']['nombre']} - DNI: {venta['cliente']['dni']}")
    print(f"Vendedor: {venta['empleado']['nombre']}")
    print("-----------------------------------")
    for item in venta['carrito']:
        p = item['producto']
        print(f"{p['nombre']} x{item['cantidad']} - S/ {item['subtotal']}")
    print("-----------------------------------")
    print(f"TOTAL: S/ {venta['total']}")
    print("===================================")

# Menú principal
def menu():
    while True:
        print("\n=== SISTEMA DE VENTAS K.M.A ===")
        print("1. Registrar proveedor")
        print("2. Realizar venta")
        print("3. Salir")
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            registrar_proveedor()
        elif opcion == "2":
            realizar_venta()
        elif opcion == "3":
            print("Gracias por usar el sistema.")
            break
        else:
            print("Opción inválida.")

menu()
