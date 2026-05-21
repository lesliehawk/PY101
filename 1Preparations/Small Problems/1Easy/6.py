# Sum or Product of Consecutive Integers
# Write a program that asks the user to enter an integer greater than 0, 
# then asks whether the user wants to determine the sum or the product 
# of all numbers between 1 and the entered integer, inclusive. 
# Finally, share the result with them.

integer = int(input("Please enter an integer greater than 0: "))
choice = input(
    'Enter "s" to compute the sum, '
    'or "p" to compute the product. '
).strip().lower()

operation = 'sum' if choice == 's' else 'product'
result = 0 if choice == 's' else 1

for number in range(1, integer + 1):
        if operation == "sum":
            result += number
        else:
            result *= number

result = print(f"The {operation} of the integers between 1 and {integer} is {result}.")