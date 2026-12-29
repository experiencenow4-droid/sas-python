montant = int(input("Monnaie à rendre : "))
bil50 = montant // 50
reste = montant % (bil50 * 50) 

bil20 = reste // 20
reste %= (bil20 * 20) 

bil10 = reste // 10
reste = montant % (bil50 * 10) 

bil5 = reste // 5
reste %= (bil5 * 5)

bil2 = reste // 2
reste %= (bil2 * 2)

bil1 = reste

print(f"Billets de 50 : {bil50}")
print(f"Billets de 20 : {bil20}")
print(f"Billets de 10 : {bil10}")
print(f"Billets de 5 : {bil5}")
print(f"Billets de 2 : {bil2}")
print(f"Billets de 1 : {bil1}")