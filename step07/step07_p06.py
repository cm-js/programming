string = input("Enter some text: ").lower()
letters = 0
digits = 0
spaces = 0

for ch in string:
    if ch.isalpha():
        letters += 1
    elif ch.isdigit():
        digits += 1
    elif ch.isspace():
        spaces += 1
    else:
        print("Unknown character spotted.")

print(f"Letters: {letters}")
print(f"Digits: {digits}")
print(f"Spaces: {spaces}")