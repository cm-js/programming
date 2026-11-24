num = int(input("Enter a number (0 to stop): "))

while num != 0:
    if (num > 0): print("Positive")
    elif (num < 0): print("Negative")
    num = int(input("Enter a number (0 to stop): "))
print("All done.")