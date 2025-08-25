#!/usr/bin/env python3

print("Lista de la compra")

lista_compra = []
producto = None

while producto != "Q":
    producto = input("Dime que quieres añadir ([Q] para salir)").upper()

    if producto != "Q" and producto not in lista_compra:
        confirmacion = input(f"¿Quieres añadir {producto} a la lista de la compra? [S/N]").upper()

        if confirmacion == "S":
            print(producto + " Añadido a la lista")
            lista_compra.append(producto)
        elif confirmacion == "N":
            print(producto + " No añadido a la lista")
        else:
            print("Opción no válida")

    elif producto != "Q" and producto in lista_compra:
        print(producto + " ya está en la lista de la compra")

print("La lista de la compra es", lista_compra)