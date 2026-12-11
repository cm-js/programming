string = input("Enter a sentence: ").lower()
vowels = 0
for i in string:
    if i in "aeiou":
        vowels += 1
print(f"Vowels: {vowels}")