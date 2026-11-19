rating = int(input("Rating (1-5): "))

if (rating > 5 or rating < 1):
    print("ERROR: Rating must be 1-5.")
else:
    print(f"Thanks for the rating of {rating}!")
