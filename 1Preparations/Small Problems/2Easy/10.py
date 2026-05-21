# When Will I Retire?
# Build a program that displays when the user will retire 
# and how many years she has to work till retirement.

from datetime import datetime

year = datetime.now().year

age = int(input("What is your age? "))
retire_age = int(input("What age would you like to retire? "))

retire_year = year + (retire_age - age)

print(f"It's {year}. You will retire in {retire_year}.")
print(f"You only have {retire_age - age} left to go!")
# What is your age? 30
# At what age would you like to retire? 70

# It's 2024. You will retire in 2064.
# You have only 40 years of work to go!