seconds = int(input("Durée en seconde : "))
hours = seconds // 3600
reste = seconds % 3600

minutes = reste // 60
seconds = reste % 60

print(f"{hours} h {minutes} min {seconds} s")