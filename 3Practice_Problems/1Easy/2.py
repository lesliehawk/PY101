# How can you determine whether a given string ends with an exclamation mark (!)? 
# Write some code that prints True or False depending on whether the string ends with an exclamation mark.

def punctuation(str):
    return str[-1] == "!"

str1 = "Come over here!"  # True
str2 = "What's up, Doc?"  # False

print(punctuation(str1))
print(punctuation(str2))