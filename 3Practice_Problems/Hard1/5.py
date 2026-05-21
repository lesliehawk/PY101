# What do you expect to happen when the greeting variable is referenced 
# in the last line of the code below?

if False:
    greeting = "hello world"

print(greeting) # the if block is False so it won't run, 
# so greeting won't be initialized so a NameError: name undefined will be thrown 