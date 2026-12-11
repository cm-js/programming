secret = input("Message: ")
hidden = ""

for ch in secret:
    if ch.isdigit():
        hidden += "*"
    else:
        hidden += ch

print(hidden)