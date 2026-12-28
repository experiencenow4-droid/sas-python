article = input("Article : ")
prix = float(input("Prix : "))
qt = int(input("Quantité : "))
pct = float(input("Remise en % : "))

print(f"{qt} x {article}")

total = prix * qt
print(f"Total : {total:.2f}")

remise = total * (pct/100)

print(f"Remise : {remise:.2f}")

apayer = total - remise

print(f"À payer : {apayer:.2f}")