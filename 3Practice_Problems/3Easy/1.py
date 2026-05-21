# Write two different ways to remove all of the elements from the following list:

numbers = [1, 2, 3, 4]

# 1
numbers.clear()

# 2
while numbers:
    numbers.pop()

print(numbers)

#3
numbers1 = [1, 2, 3, 4]

numbers2 = numbers

numbers2 = []
print(numbers1, numbers2) # [1, 2, 3, 4] []