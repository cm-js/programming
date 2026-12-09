# Lists - Data Strucutre

snacks = ["chips", "pretzels", "popcorn"]
scores = [78, 92, 75, 100]

print(snacks)
print(scores)
print(snacks[0])
print(scores[2])

# ---

names = []

names.append("Bob")
names.append("Steve")
names.append("Julie")
print(names)
print(f"There are {len(names)} names.")

# ---

prices = [2.50, 1.25, 3]

for i in prices:
    print(f"${i:.2f}")

# ---

for i in range(len(snacks)):
    print(f"{i + 1}. {snacks[i]}")

# ---

scores = []

how_many = int(input("How many scores? "))

for i in range(0, how_many):
    scores.append(int(input(f"Enter score {i + 1}: ")))

print(scores)

# ---

total = 0
passing = 0

for score in scores:
    total += score
    if (score >= 70): passing += 1

average = total / len(scores)

print(f"Total: {total}")
print(f"Average: {average:.1f}")
print(f"Passing: {passing}")

# ---

highest = scores[0]
for i in scores:
    if (i > highest): highest = i

print(f"Highest: {highest}")

# ---

print(sorted(scores))
print(sorted(scores, reverse=True))