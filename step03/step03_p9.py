SHIPPING_FEE = 5.99
GIFT_WRAP_COST = 3.00

total = float(input("Order total: "))
is_wrapped = input("Gift wrap? (y/n): ")

if (total < 50):
    total += SHIPPING_FEE
if (is_wrapped.lower() == "y"):
    total += GIFT_WRAP_COST

print(f"Final total: ${total:.2f}")
print("NOTE: Gift wrapping does not contribute to free shipping.")
