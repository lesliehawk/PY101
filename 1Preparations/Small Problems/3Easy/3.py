# Write a function that takes a short line of text and prints it within a box.

def print_in_box(text):
    width = f'+-{len(text) * '-'}-+'
    height = f'| {len(text) * ' '} |'
    quote = f'| {text} |'
    print(width)
    print(height)
    print(quote)
    print(height)
    print(width)

print_in_box('To boldly go where no one has gone before.')
# +--------------------------------------------+
# |                                            |
# | To boldly go where no one has gone before. |
# |                                            |
# +--------------------------------------------+

print_in_box('')
# +--+
# |  |
# |  |
# |  |
# +--+
# You may assume the output will always fit in your terminal window.