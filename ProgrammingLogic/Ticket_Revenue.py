fee = float(input("Enter the fee (%): "))

print("Price\t100\t200\t300\t400\t500")

for price in range(10, 60, 10):
    print(price, end="\t")
    for ticket in range(100, 600, 100):
        revenue = price * ticket * (1 - fee / 100)
        print(revenue, end="\t")
    print("")
