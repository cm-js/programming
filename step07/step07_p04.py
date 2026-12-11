first = input("First name: ").lower()
last = input("Last name: ").lower()
year = input("Graduation year: ")

print(f"Username: {last[:4]}{first[0]}{year[-2:]}")