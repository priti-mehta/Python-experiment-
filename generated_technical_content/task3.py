
def check_password(password):
    if (len(password) >= 8 and
        any(c.isupper() for c in password) and
        any(c.islower() for c in password) and
        any(c.isdigit() for c in password) and
        any(not c.isalnum() for c in password)):
        return True
    return False

pwd = input("Enter Password: ")

if check_password(pwd):
    print("Strong Password")
else:
    print("Weak Password")
