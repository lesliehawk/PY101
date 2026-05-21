# What does the last line in the following code output?

dictionary = {'first': [1]}
num_list = dictionary['first'] # references (not copies) dictionary value object [1]
num_list.append(2) # references (not copies) and appends to dictionary value list object element

print(num_list) # [1, 2]
print(dictionary) # {first, [1, 2]}