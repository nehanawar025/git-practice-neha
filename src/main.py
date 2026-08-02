from datetime import date
from utils import add, subtract

author = "Noshin Nawar Neha"
print(f"Author's Name: {author}")

print(f"Date: {date.today()}")

print()
# Calculation:

x = 12.82
y = 7.74

addition = add(x,y)
subtraction = subtract(x,y)

print(f"x + y = {addition:.2f}")
print(f"x - y = {subtraction:.2f}")