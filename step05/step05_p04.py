def avg_of_three(a, b, c):
    return (a + b + c) / 3

a = int(input("Score 1: "))
b = int(input("Score 2: "))
c = int(input("Score 3: "))
print(f"Average: {avg_of_three(a, b, c):.1f}")