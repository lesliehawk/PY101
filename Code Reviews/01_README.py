# Problem Requirements
# Print all odd numbers from 1 to 99, inclusive, with each number on a separate line.

# Staff Solution and Explanation

for number in range(1, 100):
    if number % 2 == 1:
        print(number)

# Our solution uses Python's range function to iterate over all numbers from 1 to 99. It then checks whether each number is odd using the condition number % 2 == 1 before printing it.

# Code Review for Ursula's Solution

# Launch School student Ursula has submitted a solution for this problem. Your job is to perform a code review for her solution:

# Ursula's Solution
i = 1
while i < 99:
    if i % 2 == 1:
        print(i)

    i = i + 1
# In your code review, you should be looking at the following:
Your solution initializes a counter `i` and assigned it the value 1. While i is less than 99, an if statment
checks if i % 2 is equal to 1, if it is true, and therefore i is an odd number, print is called on i, and the value of i
is printed. If the condition is false because i is even, nothing is printed. i is incremented by 1 and the next iteration
of the loop begins. When i equals 99, the loop breaks and execution ends. This means 97 is the last value printed.
The solution does not meet the problem requirements of printing up to 99. The while loops condition is set to break when i == 99, which means it will not print 99.
The code is readable and easy to understand, but `i` could be improved.
`i` is not necessarily meaningful and could even be misconstruded as index. 
Num or number would be more meaningful and readable.
The code is formatted correctly and free of syntax errors.
Though while loops are not overly complex, as the end number (99) is known, it would be more Pythonic to use a for loop and range.
That being said, the code passed the pylint test with a 10.