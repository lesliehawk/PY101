# Clean up the words
# Given a string that consists of some words 
# and an assortment of non-alphabetic characters, 
# write a function that returns that string 
# with all of the non-alphabetic characters replaced by spaces. 
# If one or more non-alphabetic characters occur in a row, 
# you should only have one space in the result 
# (i.e., the result string should never have consecutive spaces).

def clean_up(raw_text):
    text = ""
    for char in raw_text:
        if char.isalpha():
            text += char
        else:
            text += " "
    text = " ".join(text.split())
   
    if text[0] != ' ':
        text = ' ' + text
    if text[-1] != ' ':
        text += ' '

    return text



print(clean_up("---what's my +*& line?") == " what s my line ")
# True