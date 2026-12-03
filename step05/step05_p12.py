def main():
    print("Item: hoodies")
    price = float(input("Price: "))
    amt = int(input("Quantity: "))
    print(f"{amt} hoodies cost ${price * amt:.2f}")

if __name__ == "__main__":
    main()