# total = 1 ; n = 1
# total = 3 ; n = 2
# total = 6 ; n = 3

total = 0
for n in range(1, 4):
    total = total + n
    print("tour", n, "total", total)

#####################################################
#####################################################

n = 1
while n <= 3:
    n = n + 1
print("n à la sortie :", n)

#####################################################
#####################################################

while True:
    name = input("Put a name : ")
    if name == 'stop':
        break