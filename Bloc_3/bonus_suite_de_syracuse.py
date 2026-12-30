number = int(input("Départ : ")) 
counter = 0 
max = 0 
value = number
while True:    
    if number % 2 == 0:
        number /= 2
        counter += 1
        continue

    elif number == 1:
        break
        
    elif number % 2 == 1:
        number = (number * 3) + 1  
        if number > value:
            value = number
        counter += 1
        continue

print(f"{counter} étapes, maximum {int(value)}")

    

