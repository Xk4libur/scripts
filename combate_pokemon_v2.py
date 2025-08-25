#! /usr/bin/env python3

import os
from random import randint

# Tip para declarar constantes en python podemos escribir el nombre de las variables en mayusculas
VIDA_INICIAL_PIKACHU = 80
VIDA_INICIAL_SQUIRTLE = 90

TAMANIO_BARRA_VIDA = 20

vida_pikachu = max(VIDA_INICIAL_PIKACHU, 0)
vida_squirtle = max(VIDA_INICIAL_SQUIRTLE, 0)


while vida_pikachu > 0 and vida_squirtle > 0:
    # Se deselvuenven los turnos de combate

    # Turno pikachu
    print("Turno de pikachu")
    ataque_pikachu = randint(1, 2)
    if ataque_pikachu == 1:
        # Bola voltio
        print("Pikachu ataca con bola voltio")
        vida_squirtle -= 10
    else:
        print("Pikachu ataca con Onda trueno")
        vida_squirtle -= 11

    vida_squirtle = max(vida_squirtle, 0)

    barras_de_vida_pikachu = int(vida_pikachu * TAMANIO_BARRA_VIDA / VIDA_INICIAL_PIKACHU)
    print("Pikachu:     [{}{}] ({}/{})".format("*" * barras_de_vida_pikachu, " " * (TAMANIO_BARRA_VIDA - barras_de_vida_pikachu),
                                               vida_pikachu, VIDA_INICIAL_PIKACHU))

    barras_de_vida_squirtle = int(vida_squirtle * TAMANIO_BARRA_VIDA / VIDA_INICIAL_SQUIRTLE)
    print("Squirtle:     [{}{}] ({}/{})".format("*" * barras_de_vida_squirtle, " " * (TAMANIO_BARRA_VIDA - barras_de_vida_squirtle),
                                                vida_squirtle, VIDA_INICIAL_SQUIRTLE))

    input("\n Enter para continuar...\n")

    os.system('cls')

    # Turno squirtle
    print("Turno squirtle")

    ataque_squirtle = None
    while ataque_squirtle != "P" and ataque_squirtle != "A" and ataque_squirtle != "B" and ataque_squirtle != "S":
        ataque_squirtle = input("Que ataque deseas realizar? [P]lacaje, Pistola de [A]gua, [B]urbuja, [S]altar turno: ")

    if ataque_squirtle == "P":
        print("Squirtle ataca con Placaje")
        vida_pikachu -= 10
    elif ataque_squirtle == "A":
        print("Squirtle ataca con Pistola agua")
        vida_pikachu -= 12
    elif ataque_squirtle == "B":
        print("Squirtle ataca con Burbuja")
        vida_pikachu -= 9
    elif ataque_squirtle == "S":
        print("Squirtle ha saltado el turno")
        pass
    pass

    vida_pikachu = max(vida_pikachu, 0)


    barras_de_vida_pikachu = int(vida_pikachu * TAMANIO_BARRA_VIDA / VIDA_INICIAL_PIKACHU)
    print("Pikachu:     [{}{}] ({}/{})".format("*" * barras_de_vida_pikachu, " " * (TAMANIO_BARRA_VIDA - barras_de_vida_pikachu),
                                               vida_pikachu, VIDA_INICIAL_PIKACHU))

    barras_de_vida_squirtle = int(vida_squirtle * TAMANIO_BARRA_VIDA / VIDA_INICIAL_SQUIRTLE)
    print("Squirtle:     [{}{}] ({}/{})".format("*" * barras_de_vida_squirtle, " " * (TAMANIO_BARRA_VIDA - barras_de_vida_squirtle),
                                                vida_squirtle, VIDA_INICIAL_SQUIRTLE))

    input("\n Enter para continuar...\n")

    os.system('cls')


if vida_pikachu == 0 and vida_squirtle == 0:
    print("Empate")
elif vida_pikachu == 0:
    print("Squirtle gana")
elif vida_squirtle == 0:
    print("Pikachu gana")