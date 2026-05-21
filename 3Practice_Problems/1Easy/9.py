# Print a new version of the sentence given by advice that 
# ends just before the word house. 
# Don't worry about spaces or punctuation: 
# remove everything starting from the beginning of house to the end of the sentence.

# Expected output:
# Few things in life are as important as

advice = "Few things in life are as important as house training your pet dinosaur."
print(advice.index("house")) #starts at index 39
pre_advice = advice[0:38]
print(pre_advice) # Few things in life are as important as

# LS Answer
# print(advice.split("house")[0])

print(advice.split()) # returns a list of the words in the string:
# ['Few', 'things', 'in', 'life', 'are', 'as', 'important', 'as', 'house', 'training', 'your', 'pet', 'dinosaur.']

print(advice.split("house")) # returns a list of elements split at "house"
# ['Few things in life are as important as ', ' training your pet dinosaur.']

print(advice.split("house")[0])
# Returns the element at index 0 for the list split at "house":
# 'Few things in life are as important as '