# What is the output of the following code?

answer = 42

def mess_with_it(some_number):
    return some_number + 8 # 52
# + does not mutate answer, which some_number is pointing to, 
# integers are immutable

new_answer = mess_with_it(answer) # 52

print(answer - 8) # 34 