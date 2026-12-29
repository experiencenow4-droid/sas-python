vol = int(input("Volume en m³ : "))
counter = 0

if vol > 0:
    if vol >= 6:
        vol -= 6
        counter += 12
        if vol == 0:
            print(f"À payer : {counter:.2f} DH")

        vol -= 14
        counter += 70
        if vol == 0:
            print(f"À payer : {counter:.2f} DH")
        
        vol *= 8
        if vol == 0:
            print(f"À payer : {vol + counter:.2f} DH")

    else:
        vol *= 8
        print(f"À payer : {vol + counter:.2f} DH")

else:
    print("message d'erreur")
    