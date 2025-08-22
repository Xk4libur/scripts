#! /usr/bin/env python3

from random import randint

vida_charizard = 130
vida_pikachu = 100

try:
    while vida_charizard > 0 and vida_pikachu > 0:
        # Empieza el combate

        # Turno de charizard
        print(f"· Turno de charizard")
        ataque_charizard = randint(1, 3)
        if ataque_charizard == 1:
            print(f"[-] Charizard usa lanzallamas")
            vida_pikachu -= 30
        elif ataque_charizard == 2:
            print(f"[-] Charizard usa garra dragon")
            vida_pikachu -= 20
        elif ataque_charizard == 3:
            print(f"[-] Charizard usa Giro Fuego")
            vida_pikachu -= 10
        else:
            print("Selecciona un ataque")
        
        # Vida de los pokemon
        print(f"Charizard tiene {vida_charizard} puntos de vida y Pikachu tiene {vida_pikachu} puntos de vida")
        
        # Turno de pikachu
        print("· Turno de pikachu")
        ataque_pikachu = input("¿Que ataque quieres usar? (1: Rayo, 2: Cola de Hierro, 3: Electrobola) ")
        if ataque_pikachu == "1":
            print(f"[+] Pikachu usa rayo")
            vida_charizard -= 30
        elif ataque_pikachu == "2":
            print(f"[+] Pikachu usa cola de hierro")
            vida_charizard -= 10
        elif ataque_pikachu == "3":
            print(f"[+] Pikachu usa electrobola")
            vida_charizard -= 20
        else:
            print("Selecciona un ataque")

        # Salud de los pokemon
        if vida_charizard <= 0:
            print("Pikachu gana el combate")
        elif vida_pikachu <= 0:
            print("Charizard gana el combate")

except KeyboardInterrupt:
    print("Combate interrumpido por el usuario.")