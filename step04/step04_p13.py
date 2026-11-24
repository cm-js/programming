total = 0
count = 0
num = int(input("Enter a number (0 to stop): "))

while num != 0:
    total += num
    count += 1
    num = int(input("Enter a number (0 to stop): "))

print(f"You entered {count} numbers.")
print(f"Your total is {total}")