# Will the following functions return the same results?
# Try to answer without running the code or looking at the solution.

def first():
    return {
        'prop1': "hi there",
    } # returns dictionary

def second():
    return # returns None
    {
        'prop1': "hi there",
    }

print(first()) # {'prop1': 'hi there'}
print(second()) # None, bc the dictionary is not connected to the return statement

