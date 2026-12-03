# Constants
PIZZA_PRICE = 11.99
TAX_RATE = 0.0675

# Functions
def get_pizza_ct():
    # Input
    amt = int(input("How many pizzas? (1-10): "))
    while amt < 1 or amt > 10:
        # Input Range Correction
        print("Enter a value within the range.")
        amt = int(input("How many pizzas? (1-10): "))
    return amt

def calc_subtotal(pizzas):
    return pizzas * PIZZA_PRICE

def calc_tax(subtotal):
    return subtotal * TAX_RATE

def print_receipt(name, pizzas, subtotal, tax):
    print(f"--- Order for {name} ---")
    print(f"Pizzas:\t\t{pizzas}")
    print(f"Subtotal:\t${subtotal:.2f}")
    print(f"Tax:\t\t${tax:.2f}")
    print(f"Total:\t\t${subtotal + tax:.2f}")

# The Main Function
def main():
    nm = input("Name for the order: ")
    pz = get_pizza_ct()
    sb = calc_subtotal(pz)
    tx = calc_tax(sb)
    print_receipt(nm, pz, sb, tx)

if __name__ == "__main__":
    main()