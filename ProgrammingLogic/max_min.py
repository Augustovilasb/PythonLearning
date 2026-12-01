shopListRun = []

for info in range(5):
    item = input("Enter item: ")
    price = float(input("Enter price: "))
    shoppingList = [item, price]
    shopListRun.append(shoppingList)

print("")
print("*"*25)
print("Venda do petista burro")
print("*"*25)
print("{0:<15}".format("item") + "{0:<15}".format("Price"))
print("*"*25)
for row in shopListRun:
    for col in row:
        print("{0:<15}".format(col), end="")
    print()
print("*"*25)
