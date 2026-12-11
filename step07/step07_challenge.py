MIN_LENGTH = 8

def count_digits(text):
    count = 0
    for ch in text:
        if ch.isdigit():
            count += 1

    return count

def count_uppercase(text):
    count = 0
    for ch in text:
        if ch.isupper():
            count += 1

    return count

def check(pw):
    strong = True
    if len(pw) < 8:
        strong = False
        print("- Needs at least 8 characters")
    if count_digits(pw) < 1:
        strong = False
        print("- Needs at least 1 digit")
    if count_uppercase(pw) < 1:
        strong = False
        print("- Needs at least 1 uppercase characters")

    return strong

def main():
    pw = input("New Password: ")
    strong = check(pw)

    while strong == False:
        pw = input("New Password: ")
        strong = check(pw)

    print(f"Password accepted. It has {len(pw)} characters.")


if __name__ == "__main__":
    main()