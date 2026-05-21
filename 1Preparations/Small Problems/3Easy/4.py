# Stringy Strings
# Write a function that takes one argument, a positive integer, 
# and returns a string of alternating '1's and '0's, 
# always starting with a '1'. 
# The length of the string should match the given integer.

def stringy(num):
    if num % 2 == 0:
        return ('10' * int(num / 2))
    else:
        return (f'{'10' * int(num / 2)}1')
    
# LS Answer
# def stringy(size):
#     result = ""
#     for idx in range(size):
#         digit = '1' if idx % 2 == 0 else '0'
#         result += digit

#     return result

print(stringy(6) == "101010")           # True
print(stringy(9) == "101010101")        # True
print(stringy(4) == "1010")             # True
print(stringy(7) == "1010101")          # True