# Name: Cody M
# Date: 11/24/26
# Program: Loops
# Desc: Repeating functions and counting

# Loop: A function that repeats itself a set amount of times

# No Loops
print(1)
print(2)
print(3)
print(4)
print(5)
print("---")
# Basic Loops
for number in range(1, 6):
    print(number)
print("---")

for number in range(2, 12, 2):
    print(number, end=" ")
print("\n---")

# While Loop
count = 1

while count <= 5:
    print(count)
    count += 1

print("Done")
print("---")

# Totals & Counters
total = 0
num = 1
while num <= 4:
    total += num
    num += 1

print(f"The total is {total}")
print("---")

# Loops w/ User Input
total = 0
number = int(input("Enter a number (0 to stop): "))

while number != 0:
    total += number
    number = int(input("Enter a number (0 to stop): "))

print(f"The total is {total}")
print("---")

# Loops w/ User Input cont.
rating = int(input("Rate the movie (1-10): "))

while rating < 1 or rating > 10:
    print("Please enter 1 to 10.")
    rating = int(input("Rate the movie (1-10): "))

print(f"Your rating: {rating}")
print("---")

# For Loops
for i in range(1, 4):
    print(f"{i} x 7 = {i * 7}")
print("---")

total = 0

for count in range(3):
    score = int(input("Test score: "))
    total += score

average = total / 3
print(f"Average: {average:.1f}")
print("---")

# Strings with Loops
points = int(input("Points: "))

bar = ""
for count in range(points):
    bar += "*"

print(f"Chart: {bar}")