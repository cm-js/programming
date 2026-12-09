items = []

nextItem = ""
while (nextItem != "done"):
    nextItem = input("Item (done to stop): ")
    if (nextItem != "done"): items.append(nextItem)

print(f"You packed {len(items)} items:")
for i in items:
    print(f"- {i}")