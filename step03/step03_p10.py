member = input("Club member? (y/n): ")
grade = int(input("Grade: "))

if (grade == 12 and member.lower() == "y"):
    print("Your price: $3")
elif (member.lower() == "y"):
    print("Your price: $5")
else:
    print("Your price: $8")
