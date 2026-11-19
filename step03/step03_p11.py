days = int(input("Days late: "))

if (days == 0):
    print("Your book is on time.")
elif (days > 0):
    fee = 0.25 * days
    if (fee > 5):
        fee = 5
    print(f"Late fee: ${fee:.2f}")
else:
    print("ERROR: Input must not be negative.")
