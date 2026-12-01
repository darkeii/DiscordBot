
def remove_space(text):
    chars = []
    for char in text:
        if char != " ":
            chars.append(char)
    return "".join(chars)

def spin(items):
    items = remove_space(items.lower())
    items = items.split(",")

    return items

user_input = input(">> ")
print(spin(user_input))

