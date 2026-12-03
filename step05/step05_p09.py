def calculate_area(w, h):
    return w * h

def calculate_parimeter(w, h):
    return (2 * w) + (2 * h)

width = int(input("Width: "))
height = int(input("Height: "))
print(f"Area: {calculate_area(width, height)}")
print(f"Perimeter: {calculate_parimeter(width, height)}")