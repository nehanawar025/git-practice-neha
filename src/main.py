from datetime import date
from utils import add, subtract, multiply, divide

author = "Noshin Nawar Neha"
print(f"Author's Name: {author}")

print(f"Date: {date.today()}")

print()
# Calculation:

x = 12.82
y = 7.74

addition = add(x,y)

subtraction = subtract(x,y)

multiplication = multiply(x,y)

division = divide(x,y)


print(f"x + y = {addition:.2f}")

print(f"x - y = {subtraction:.2f}")

print(f"x * y = {multiplication:.2f}")

print(f"x / y = {division:.2f}")

print(f"x / y = {divide(x,0)}")
