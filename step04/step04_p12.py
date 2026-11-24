name = input("Player name: ")
score = int(input("Points scored: "))

bar = ""
for i in range(score):
    bar += "*"
print(bar)