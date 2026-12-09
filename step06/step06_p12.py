def average(nums):
    total = 0
    for i in nums: total += i
    return i / len(nums)

print(f"Quiz Average: {average([32, 48, 3, 93, 54]):.2f}")
print(f"Test Average: {average([14, 98, 92, 84, 75, 68]):.2f}")