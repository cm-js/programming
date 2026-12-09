players = []

print("Please enter the names of 3 players.")
for i in range(3):
    players.append(input("Player Name: "))

print(f"Team: {", ".join(players)}")