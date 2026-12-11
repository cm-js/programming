# Contestant: Cody M

# Constants
DAY_NAMES = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
MAX_CANS = 200
GOAL = 300

# Vars
cans = []
cans_total = 0
highest_day = 0

# Asks for can amt inputs and pushes each result to an array
def get_cans():
    for day in range(len(DAY_NAMES)):
        amt = int(input(f"{DAY_NAMES[day]} Cans (0-{MAX_CANS}): "))
        while amt > MAX_CANS or amt < 0:
            print("Enter an amount within the range.")
            amt = int(input(f"{DAY_NAMES[day]} Cans (0-{MAX_CANS}): "))

        cans.append(amt)

# Calculates the total cans from the items in the array
def calculate_total(cans):
    amt = 0
    for i in cans:
        amt += i
    
    return amt

# Compares each can amt to the highest and sets the index of it in the array if so
def find_highest(cans):
    day = 0
    for i in range(len(cans)):
        if cans[i] > cans[day]: day = i

    return day

# Gets the day name of a given can amt, or "None" if none are found
def find_day(cans, value):
    val = "None"
    for i in range(len(cans)):
        if cans[i] == value:
            val = DAY_NAMES[i]

    return val


def main():
    # Get initial values and calculate them
    print("Welcome to the Food Drive Tracker!")
    get_cans()
    cans_total = calculate_total(cans)
    highest_day = find_highest(cans)

    # Print header
    print("=" * 20)
    print("Food Drive Report")
    print("=" * 20)

    # Print the can amt for each day
    for i in range(len(cans)):
        space = 11 - len(DAY_NAMES[i])
        print(f"{DAY_NAMES[i]} {" " * space} {cans[i]}")

    # Print the results of the drive overall
    print("-" * 20)
    print(f"Total cans: {cans_total}")
    print(f"Average per day: {(cans_total / 5):.2f}")
    print(f"Best day: {DAY_NAMES[highest_day]} ({cans[highest_day]})")

    # Print a msg related to if the goal was met or not
    if cans_total > GOAL:
        print("Goal met! Great job!")
    else:
        print(f"{GOAL - cans_total} cans short of the goal.")

if __name__ == "__main__":
    main()