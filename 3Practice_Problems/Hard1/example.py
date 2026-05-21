def is_an_ip_number(word):
    return int(word) in range(0, 256)

def is_dot_separated_ip_address(input_string):
    dot_separated_words = input_string.split(".")
    if len(dot_separated_words) != 4:
        return False
    while len(dot_separated_words) > 0:
        word = dot_separated_words.pop()
        print(word)
        if not is_an_ip_number(word):
            return False

    return True

print(is_dot_separated_ip_address("10.4.5.11")) # True
print(is_dot_separated_ip_address("4.5.5")) # False
print(is_dot_separated_ip_address("1.2.3.4.5")) # False