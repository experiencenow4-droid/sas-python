prix = int(input('Prix au compteur : '))
hr = int(input('Heure (0 à 23) : '))

if hr >= 0 and prix > 0:     
    if hr == 24:
        print('erreur')
    elif hr >= 20 or hr < 6:
        prix *=  1.5

    else:
        prix = prix

else:
    print("erreur")

print(f"À payer : {prix:.2f}") 
