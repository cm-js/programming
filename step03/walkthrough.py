# Name: Cody M
# Date: 11/9/26
# Program: Conditional statements
# Desc: Pratice with if statements and booleans

# If Statement: a function that only runs if the conditional is true
# And/Or/Not: Statements that modify a conditional


# Comparison
age = 16
print(age >= 16)
print(age == 18)
print(age != 18)
print("\n")

# If statement
score = int(input("Score: "))
if score >= 90:
    print("Great job!")
print("Done.")

# If/Else statements
if score >= 70:
    print("You passed.")
else:
    print("You did not pass.")

# Elif statements (else if shorthand)
if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
else:
    grade = "F"
print(f"Grade: {grade}")

# And, Or, Not
if age < 0 or age > 120:
    print("Error: age must be 0 to 120.")
elif age >= 13 and age <= 19:
    print("You are a teenager.")
else:
    print("You are not a teenager.")

# Comparing text
day = input("Day of the week: ")

if day.lower() == "tuesday":
    print("Half-price day!")
else:
    print("Regular price.")

# Multiple "if"s
total = 11.00
three_d = input("3D? (y/n): ")

if day.lower() == "tuesday":
    total = total - 3.00
if three_d.lower() == "y":
    total = total + 2.50

print(f"Total: ${total:.2f}")
