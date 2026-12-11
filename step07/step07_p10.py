ready = input("Ready to start? (yes/no): ").strip().lower()

while ready != "yes" and ready != "no":
    print("Please type yes or no.")
    ready = input("Ready to start? (yes/no): ").strip().lower()

print(f"You said {ready}.")