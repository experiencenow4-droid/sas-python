ht = int(input("Hauteur : "))
for i in range(0, ht+1):
    print(" " * (ht) + "*"*(2 * i-1))
    ht -= 1
