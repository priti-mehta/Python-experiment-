def validate_password(password):
    letter = False
    digit = False
    special = False

    for ch in password:
        if ch.isalpha():
            letter = True
        elif ch.isdigit():
            digit = True
        else:
            special = True

    if len(password) >= 8 and letter and digit and special:
        return True
    return False


password = input("Enter Password: ")

if validate_password(password):
    print("Valid Password")
else:
    print("Invalid Password")