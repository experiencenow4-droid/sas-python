# 17 est impair
# 18 est pair
# 19 est impair

number =  -4
if number % 2 == 0:
    print('Le nombre est pair')

else:
    print('Le nombre est impair')

##############################################################################

note = 19
if note >= 10:
    print("passable") # it stops at 'passable' because its true so no need to continue

elif note >= 14:
    print("bien")

else:
    print("non admis")

##############################################################################

note = 22
if 0 <= note <= 20: 
    print("la note est entre 0 et 20")

else:
    print('la note doit étre comprise entre 0 et 20')
    