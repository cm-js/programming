scores = [88, 64, 92, 71, 55, 79, 100]

passing = 0
for i in scores:
    if (i >= 70): passing += 1

print(f"{passing} of {len(scores)} scores are passing.")