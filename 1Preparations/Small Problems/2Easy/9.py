# How Old is Teddy?
# Build a program that randomly generates and prints Teddy's age. 
# To get the age, you should generate a random number between 20 and 100, inclusive.

import random

name = (input("What is the name of your teddy? ")).strip()

if not name:
    name = "Teddy"

num = random.randint(20, 100)
print(f"{name} is {num} years old!")
# Teddy is 69 years old!