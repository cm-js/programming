prices = [4.99, 12.50, 3.25, 8.00]

total = 0
for i in prices:
    total += i

average = total / len(prices)

print(f"Total: ${total:.2f}")
print(f"Average: ${average:.2f}")