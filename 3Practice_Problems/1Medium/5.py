# What do you think the following code will output?

nan_value = float("nan") # 1st nan
# coerce a string to a float, float nan is not a number / undefined
print(nan_value == float("nan")) # 2nd nan
# False, nan is not equal to anything, even itself
# If nan means we don't know what the value is,
# unknown == unknown cannot equal True 

# Bonus Question: How can you reliably test if a value is nan?
import math
math.isnan(nan_value) # use instead of == to check for nan