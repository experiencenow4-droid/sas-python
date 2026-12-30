compteur = 1
while True:
    numero = int(input("Ton nombre : "))
    if numero > 37:
        print("Trop grand")
        compteur += 1


    elif numero < 37:
        print("Trop petit")
        compteur += 1

    else:
        print(f"Bravo, trouvé en {compteur} essais")
        break
