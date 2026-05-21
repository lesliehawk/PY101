# Given the following similar sets of code, what will each code snippet print?

# A)

def mess_with_vars(one, two, three):
    one = two #=> ["two"] # variable shadowing
    two = three #=> ["three"] # local variables are being referenced not global
    three = one #=> ["two"] # and variable reassignment does not mutate the list 

one = ["one"]
two = ["two"]
three = ["three"]

mess_with_vars(one, two, three)

print(f"one is: {one}") # one is: ['one']
print(f"two is: {two}") # two is: ['two']
print(f"three is: {three}")  # three is: ['three']

# B)

def mess_with_vars(one, two, three):
    one = ["two"] # variable shadowing, local variables are pointing to global objects
    two = ["three"] # but reassignment of local variables isn't changing what the global variables point to
    three = ["one"]

one = ["one"] 
two = ["two"]
three = ["three"]

mess_with_vars(one, two, three) 

print(f"one is: {one}") # one is: ['one']
print(f"two is: {two}") # two is: ['two']
print(f"three is: {three}")  # three is: ['three']


# C)

def mess_with_vars(one, two, three):
    one[0] = "two" # still variable shadowing but this time indexed assignment is used 
    two[0] = "three" # (specific elements in the collection are referenced)
    three[0] = "one" # which allows them to be mutated in place

one = ["one"]
two = ["two"]
three = ["three"]

mess_with_vars(one, two, three)

print(f"one is: {one}") # one is: ['two']
print(f"two is: {two}") # two is: ['three']
print(f"three is: {three}")  # three is: ['one']