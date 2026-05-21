# ddaaiillyy ddoouubbllee
# Write a function that takes a string argument 
# and returns a new string that contains the value of the original string 
# with all consecutive duplicate characters collapsed into a single character.

def crunch(text):
    new_string = []
    for idx in range(0, len(text)):
        if idx == len(text) - 1:
            new_string.append(text[idx])
        elif text[idx] == text[idx + 1]:
            continue
        else:
            new_string.append(text[idx])

    return "".join(new_string)

# These examples should all print True
print(crunch('ddaaiillyy ddoouubbllee') == 'daily double')
print(crunch('4444abcabccba') == '4abcabcba')
print(crunch('ggggggggggggggg') == 'g')
print(crunch('abc') == 'abc')
print(crunch('a') == 'a')
print(crunch('') == '')