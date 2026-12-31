import math

def factorielle(num):
    produit = 1
    for i in range(1, num+1):
        produit *= i

    return produit

a = factorielle(4)
print(a)

# For "est_carre_parfait" i have two distinct ways to get True or False 

def est_carre_parfait(num):
    i = -1
    while True:
        i += 1
        if i == num:
            print(i)
            if i == 0:
                return True
            return False
            
        elif i**2 != num:
            print(i)
            continue

        elif i**2 == num:
            return True
    
        

# def est_carre_parfait(num):
#     racine = num ** 0.5
#     for i in range(0, 2):
#         racine *= racine 
#         if racine == num:
#             return True
    
#         else:
#             return False

# b = est_carre_parfait(10000)
# print(b)








