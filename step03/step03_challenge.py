# Constants
CHILD_PRICE = 4.00
STUDENT_PRICE = 6.00
ADULT_PRICE = 9.00
WEEKEND_CHARGE = 2.00
TOWEL_PRICE = 1.50

# Inputs
name = input("Name: ")
age = int(input("Age: "))
weekday = input("Day of the Week: ")
towel = input("Rent a towel? (y/n): ")
print("\n")

# Error catch
if (age < 5 or age > 100):
    print("ERROR: Age must be from 5-100.")
    exit()
if (towel.lower() != "y" and towel.lower() != "n"):
    print("ERROR: Unknown argument for 'Rent a towel'.")
    exit()

# Calculations & Prints
print(f"--- Day Pass for {name} ---")
total = 0

if (age < 13):
    pass_type = "Child"
    base_price = CHILD_PRICE
elif (age >= 19):
    pass_type = "Adult"
    base_price = ADULT_PRICE
else:
    pass_type = "Student"
    base_price = STUDENT_PRICE
print(f"Pass Type:\t{pass_type}")
print(f"Base Price:\t${base_price:.2f}")
total += base_price

# Weekday calculations (uses the first 3 letters for abbreviations)
if (weekday.lower()[:3] == "sat" or  weekday.lower()[:3] == "sun"):
    print(f"Weekend:\t${WEEKEND_CHARGE:.2f}")
    total += WEEKEND_CHARGE

# Total Calculations
if (towel.lower() == "y"):
    print(f"Towel:\t\t${TOWEL_PRICE:.2f}")
    total += TOWEL_PRICE

print(f"TOTAL:\t\t${total:.2f}")
