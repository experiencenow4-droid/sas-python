import math

x1 = float(input('x1 = '))
y1 = float(input('y1 = '))
x2 = float(input('x2 = '))
y2 = float(input('y2 = '))

print(f'x1 : {x1}')
print(f'y1 : {y1}')
print(f'x2 : {x2}')
print(f'y2 : {y2}')

distance_carre = (x2 - x1)**2 + (y2 - y1)**2
distance = math.sqrt(distance_carre)

print(f"Distance : {distance:.2f}")