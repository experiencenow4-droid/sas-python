# 12 is an integer
# "12" is a string
# 12.0 is a float

print(f"12 is a {type(12)} and '12' is a {type("12")} and for 12.0 is a {type(12.0)}")

print("_" * 20)
print("_" * 20)

a = 1
b = 2
c = 0

print(f"a = {a} et b = {b} et c = {c}")

c = a
a = b
b = c

print(f"a = {a} et b = {b} et c = {c}")

print("_" * 20)
print("_" * 20)

number = input('Put a number in : ')

double = number * 2

print(f"The double of {number} is {double}")
