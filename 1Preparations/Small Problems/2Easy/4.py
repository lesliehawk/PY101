# Squaring an Argument
# Using the multiply function from the "Multiplying Two Numbers" exercise, 
# write a function that computes the square of its argument 
# (the square is the result of multiplying a number by itself).

def multiply(num1, num2):
    return num1 * num2

def square(num):
    return multiply(num, num)

def power(num, exponent):
    count = exponent
    total = 1
    while count > 0:
        total = multiply(total, num)
        count -= 1
    return total

print(square(5) == 25)   # True
print(square(-8) == 64)  # True
print(power(5, 3) == 125) # True