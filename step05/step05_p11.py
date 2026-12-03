def bigger(a, b):
    return a if a > b else b

one = int(input("First num: "))
two = int(input("Second num: "))
print(f"The bigger number is {bigger(one, two)}")