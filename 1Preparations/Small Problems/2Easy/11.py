# Get Middle Character
# Write a function that takes a non-empty string argument 
# and returns the middle character(s) of the string. 
# If the string has an odd length, you should return exactly one character. 
# If the string has an even length, you should return exactly two characters.

# def center_of(string):
#     length = len(string)
#     mid = length // 2

#     if length % 2 == 0: # even
#         return string[mid - 1:mid + 1]
#     else: # odd
#         return string[mid]

# Refactored
def center_of(string):
    mid = len(string) // 2
    return string[mid] if len(string) % 2 else string[mid-1:mid+1]

print(center_of('I Love Python!!!') == "Py")    # True
print(center_of('Launch School') == " ")        # True
print(center_of('Launchschool') == "hs")        # True
print(center_of('Launch') == "un")              # True
print(center_of('Launch School is #1') == "h")  # True
print(center_of('x') == "x")                    # True