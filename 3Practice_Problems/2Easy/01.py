# Write two distinct ways of reversing the list without mutating the original list.

# 1
numbers = [1, 2, 3, 4, 5]     # [5, 4, 3, 2, 1]

index = len(numbers) - 1
reversed_numbers = []

while index >= 0:
    reversed_numbers.append(numbers[index])
    index -= 1

print(numbers) # [1, 2, 3, 4, 5]
print(reversed_numbers) # [5, 4, 3, 2, 1]

#2
numbers = [1, 2, 3, 4, 5]
reversed_numbers = list(reversed(numbers))

print(numbers) # [1, 2, 3, 4, 5]
print(reversed_numbers) # [5, 4, 3, 2, 1]

# 3
reversed_numbers = numbers[::-1]

print(numbers) # [1, 2, 3, 4, 5]
print(reversed_numbers) # [5, 4, 3, 2, 1]