SECRET = "python"
guess = input("Guess the word: ")

if (guess.lower() == SECRET):
    print("Correct!")
else:
    print("Wrong.")
