#############################################################
##################### Exercice 1 ############################
#############################################################

#The reason why the second function returned "None", its because we didn't return the value to the function

#############################################################
##################### Exercice 2 ############################
#############################################################

def double(x):
    return x * 2

assert double(0) == 2 #AssertionError
assert double(4) == 8
assert double(-1) == -2
print("tout va bien")

#############################################################
##################### Exercice 3 ############################
#############################################################

def mention(note):
    
    if 0 <= note <= 20:
        if note >= 16:
            print("Très bien")
        elif note >= 14:
            print("Bien")
        elif note >= 12:
            print("Assez bien")
        elif note >= 10:
            print("Passable")
        else:
            print("Non admis")
    
    else:
        print("Note invalide")

mention(12)