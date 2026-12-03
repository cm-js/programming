# To fahrenheit w/ parameter Celcius
def to_f(c):
    return (c * (9 / 5)) + 32

print("Celcius\tFahrenheit")
for i in range(0, 101, 20):
    print(f"{i}\t{to_f(i)}")