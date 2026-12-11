word = input("Enter a word: ").lower()
newStr = ""

for ch in range(len(word)):
    newStr += word[len(word) - ch - 1]

print(f"Backwards: {newStr}")

if word == newStr:
    print("It's a palindrome!")
else:
    print("Not a palindrome.")