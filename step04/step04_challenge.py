# Const
PASSING_SCORE = 70

# Input - Student Amt
students = int(input("How many students? (1-30): "))
while students < 1 or students > 30:
    print("Your number is out of range.")
    students = int(input("How many students? (1-30): "))

# Score variables
total = 0
passing = 0

# Input - Student Scores
for i in range(students):
    score = int(input(f"Score for student {i + 1}: "))
    while score < 0 or score > 100:
        print("Enter a number from 0-100")
        score = int(input(f"Score for student {i + 1}: "))

    total += score
    if (score >= 70): passing += 1

# Outputs
print("\n--- Class Summary ---")
print(f"Students: {students}")
print(f"Average: {total / students:.1f}")
print(f"Passing: {passing}")

# Output - Chart
bar = ""
for i in range(passing):
    bar += "#"
print(f"Chart: {bar}")