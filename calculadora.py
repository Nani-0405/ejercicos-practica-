"""Tienda online de galletas."""

PRECIO_GALLETA = 500
ENVIO_NORMAL = 2500
MINIMO_ENVIO_GRATIS = 10000


# ---------- FUNCIONES ----------

def calcular_total(precio, cantidad):
    return precio * cantidad


def calcular_envio(total_compra):
    if total_compra >= MINIMO_ENVIO_GRATIS:
        return 0
    else:
        return ENVIO_NORMAL


def pedir_cantidad():
    while True:
        try:
            cantidad = int(input("¿Cuántas galletas quieres? "))
            if cantidad > 0:
                return cantidad
            print("Error: la cantidad debe ser mayor a 0.")
        except ValueError:
            print("Error: debes ingresar un número entero.")


def pedir_sabor():
    while True:
        sabor = input("¿Qué sabor quieres? (chocolate / avena / limón): ").lower()
        if sabor in ["chocolate", "avena", "limón"]:
            return sabor
        print("Ese sabor no existe. Elige uno de la lista.")


# ---------- PROGRAMA PRINCIPAL ----------

print("¡Bienvenido a la tienda online de galletas!")

total_vendido = 0

while True:
    print("\n=== MENÚ ===")
    print("1.- Hacer un pedido")
    print("2.- Ver total vendido hoy")
    print("3.- Salir")

    try:
        opcion = int(input("Elige una opción: "))
    except ValueError:
        print("Error: debes ingresar un número del 1 al 3.")
        continue

    if opcion == 1:
        nombre = input("¿Cómo te llamas? ")
        sabor = pedir_sabor()
        cantidad = pedir_cantidad()

        total_galletas = calcular_total(PRECIO_GALLETA, cantidad)
        envio = calcular_envio(total_galletas)
        total_final = total_galletas + envio

        total_vendido += total_final

        print("\n--- RESUMEN DEL PEDIDO ---")
        print("Gracias,", nombre)
        print("Pedido:", cantidad, "galletas de", sabor)
        print("Galletas:", total_galletas)
        print("Envío:", envio)
        print("Total a pagar:", total_final)

    elif opcion == 2:
        print("Total vendido hoy:", total_vendido)

    elif opcion == 3:
        print("¡Gracias por visitar nuestra tienda, hasta pronto!")
        break

    else:
        print("Opción inválida. Elige un número del 1 al 3.")