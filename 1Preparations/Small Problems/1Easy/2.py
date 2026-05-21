# Print all odd numbers from 1 to 99, inclusive, 
# with each number on a separate line.

# Bonus Question: Can you solve the problem by iterating over just the odd numbers?
print("What number do you want to start counting from?")
start = int(input())
print("What number do you want to count to?")
end = (int(input())) + 1

for num in (range(start,end, 2)):
    print(num)
