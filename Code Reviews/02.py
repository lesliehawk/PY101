def is_leap_year(year):
    is_a_leap_year = False
    if year % 4 == 0:
        is_a_leap_year = True
    if year % 100 == 0:
     is_a_leap_year = False
    if year % 400 == 0:
            is_a_leap_year = True
    return is_a_leap_year

# These examples should all print True
print(is_leap_year(1) == False)
print(is_leap_year(2) == False)
print(is_leap_year(3) == False)
print(is_leap_year(4) == True)
print(is_leap_year(1000) == False)
print(is_leap_year(1100) == False)
print(is_leap_year(1200) == True)
print(is_leap_year(1300) == False)
print(is_leap_year(1751) == False)
print(is_leap_year(1752) == True)
print(is_leap_year(1753) == False)
print(is_leap_year(1800) == False)
print(is_leap_year(1900) == False)
print(is_leap_year(2000) == True)
print(is_leap_year(2023) == False)
print(is_leap_year(2024) == True)
print(is_leap_year(2025) == False)

The solution meets the problem requirements by returning True for each test.
However, the code is a little overly complex and not easy to understand. 
The variable `is_a_leap_year` shadows the function name and is confusing to the reader.
The code is not formatted correctly as the indentations on line 6 and 8 are too little and too much, respectively. 
They should all line up with the correct indention of line 4. 
The solution logic, though it works, is ordered in a way that needs more lines of code than necessary for the solution.
The if conditional structure is the right idea, but using only if statements and not elif and else makes for the variable setting the False condition.
The variable and set condition would not be necessary if the order of logic was flipped and in line with the order of the instructions.