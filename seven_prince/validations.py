


def validate_name():
    name = input("enter your name: ")
    while name.strip() == 0:
        name = input("Enter again: ")
    return name