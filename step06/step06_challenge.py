# Vars
GOAL = 10000
steps = []
total = 0
best_day = 0
goal_reached = 0
days = int(input("How many days? (1-7): "))
while (days < 1 or days > 7):
    print("Please enter a number within the range.")
    days = int(input("How many days? (1-7): "))

# Step inputs
for i in range(days):
    amt = int(input(f"Steps on day {i + 1}: "))
    steps.append(amt)
    total += amt
    if (steps[i] > steps[best_day]): best_day = i
    if (amt >= GOAL): goal_reached += 1

# Print results
print("--- Step Report ---")
print(f"Total Steps: \t{total}")
print(f"Average: \t{(total / len(steps)):.2f}")
print(f"Best Day: \tDay {best_day + 1} ({steps[best_day]} steps)")
print(f"Goal Reached: \t{goal_reached} of {len(steps)} days")
print(f"Sorted: \t{sorted(steps)}")