def est_premier(num):
    if num == 2 or num == 3:
        return True

    elif num % 2 == 0:
        return False
    
    index = int(num**0.5)
    for i in range(3, index+1, 2):
        if num % i == 0:
            return False
    return True
    
def compter_premiers(num):
    counter = 0
    for i in range(2 ,num + 1):
        if est_premier(i):
            counter += 1
            continue

        else:
            continue

    return counter

print(est_premier(97))
print(est_premier(91))
print(compter_premiers(100))

            

        



