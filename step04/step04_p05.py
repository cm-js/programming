PASSWORD = "python123"

userinput = input("Enter the password: ")

while userinput != PASSWORD:
    print("Try again!")
    userinput = input("Enter the password: ")

print("Access granted.")