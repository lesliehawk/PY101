# Starting with the string:

first_famous_words = "Four score and " 
famous_words = "seven years ago..."

# Show two different ways to create a new string with "Four score and " 
# prepended to the front of the string referenced by famous_words.

print("Four score and " + famous_words) # concatenation
print(f"{first_famous_words}{famous_words}") # interpolation

