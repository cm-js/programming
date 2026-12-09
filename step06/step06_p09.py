temps = [61, 58, 67, 72, 64, 59, 70]

lowest = 0
for i in range(len(temps)):
    if (temps[i] < temps[lowest]): lowest = i

print(f"Lowest: {temps[lowest]} on Day {lowest + 1}")