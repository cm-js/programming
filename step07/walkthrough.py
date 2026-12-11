word = "Python"

print(word[0])
print(word[-1])

# ---

code = "MCCC-2027-SE"

print(code[5:9])
print(code[:5])

# ---

text = input("Enter some text: ").lower()

count = 0
for char in text:
    if char == "j":
        count += 1

print(f"The letter j appears {count} times.")

# ---

txt = input("Enter some text: ").lower()

letters = 0
digits = 0

for ch in text:
    if ch.isalpha():
        letters += 1
    elif ch.isdigit():
        digits += 1
    else:
        print("Detected invalid character.")

print(f"Letters: {letters}")
print(f"Digits: {digits}")

# ---

hidden = ""

for ch in txt:
    if ch.isdigit():
        hidden += "#"
    else:
        hidden += ch

print(hidden)

# ---

answer = input("Continue? (y/n): ").strip().lower()

if answer == "y":
    print("Continuing.")
else:
    print("Game over.")

# ---

sentence = "Christmas time is here."
words = sentence.split()

print(words)