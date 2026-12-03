def is_even(num):
    return num % 2 == 0

num = int(input("Enter a number: "))
result = "even" if is_even(num) else "odd"
print(f"{num} is {result}")