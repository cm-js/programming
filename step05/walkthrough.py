def print_welcome():
    print("Welcome to Software Engineering!")
    print("-" * 30)

print_welcome()

# ---

def greet(name):
    print(f"Hello, {name}!")

greet("Cody")

# ---

def print_score(name, score):
    print(f"{name} scored {score}.")

print_score("Jacob", 0)

# ---

def add_tax(price):
    total = price * 1.07
    return total

cost = add_tax(111.00)
print(f"Cost: ${cost:.2f}")

# ---

def double(number):
    return number * 2

print(f"The total is: {double(4) + double(10)}")

# ---

def get_area(width, height):
    return(width * height)

area = get_area(10, 15)
print(f"Your wall has an area of {area}ft")

# ---

def calculate_tip(bill, percent):
    """
    PURPOSE: Work out the tip on a restaurant bill.
    PARAMETERS: Bill (float) - The bill amt
                Percent (int) - The tip amt
    RETURNS: The tip amt (float)
    """
    return (bill * (percent / 100))

print(f"A 20% tip on a bill of $41.59 is ${calculate_tip(41.59, 20):.2f}")

# ---

def letter_grade(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"

for score in [50, 73, 81, 79, 64]:
    print(f"{score}: {letter_grade(score)}")

# ---
def main():
    print("Main function is running!")


if __name__ == "__main__":
    main()