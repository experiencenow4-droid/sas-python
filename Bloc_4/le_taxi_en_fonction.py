def prix_course(compteur, heure):
    if heure >= 0 and compteur > 0:     
        if heure == 24:
            return 'erreur'
        elif heure >= 20 or heure < 6:
            compteur *=  1.5

        else:
            compteur = compteur

    else:
        return 'erreur'

    return compteur

assert prix_course(10, 19) == 10
assert prix_course(10, 20) == 15
assert prix_course(10, 5) == 15