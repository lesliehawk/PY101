# debug.py

import pdb

counter = 1

while counter <= 5:
    print(counter)
    pdb.set_trace()  # Adds breakpoint
    counter += 1