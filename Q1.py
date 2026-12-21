# Username Validation System
username = input("Enter your username: ")

if username.strip() == "":
    print("Invalid Username")
    print("Reason: Username cannot contain only spaces")
elif len(username) < 5:
    print("Invalid Username")
    print("Reason: Minimum 5 characters required")
elif username.lower() == "admin":
    print("Invalid Username")
    print("Reason: Admin is not allowed")
else:
    print("Valid Username")
