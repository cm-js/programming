string = input("Sentence: ").lower()
letter = input("Letter: ")
count = 0

for ch in string:
    if ch in letter:
        count += 1

print(f"'{letter}' appears {count} times")