age = int(input("Age: "))
permit = input("Have a permit? (y/n): ")

if (age >= 18 and permit.lower() == "y"):
    print("You can drive.")
elif (age >= 15 and permit.lower() == "y"):
    print("You can drive with an adult.")
else:
    print("Not yet.")
