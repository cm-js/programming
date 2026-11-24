total = 0

for count in range(5):
    score = int(input("Test score: "))
    total += score

average = total / 5
print(f"Average: {average:.1f}")