# What will the following two lines of code output?

print(0.3 + 0.6)
print(0.3 + 0.6 == 0.9)
# Don't look at the solution before you answer.

# .9
# True

# LS Answer
# 0.8999999999999999
# False

# solves the gotcha:
import math

print(0.3 + 0.6)
print(math.isclose(0.3 + 0.6, 0.9))