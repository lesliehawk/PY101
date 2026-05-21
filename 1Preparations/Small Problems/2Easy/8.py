# Odd Lists
# Write a function that returns a list that contains 
# every other element of a list that is passed in as an argument. 
# The values in the returned list should be those values that are 
# in the 1st, 3rd, 5th, and so on elements of the argument list.

def oddities(list):
    odd_list = []
    for elem in list:
        if list.index(elem) % 2 == 0:
            odd_list.append(elem)
    return odd_list

def evens(lst):
    return lst[1::2]

print(oddities([2, 3, 4, 5, 6]) == [2, 4, 6])  # True
print(oddities([1, 2, 3, 4]) == [1, 3])        # True
print(oddities(["abc", "def"]) == ['abc'])     # True
print(oddities([123]) == [123])                # True
print(oddities([]) == [])                      # True
# Bonus question: Try to solve the problem using list slicing.
print(evens([1, 2, 3, 4]))


