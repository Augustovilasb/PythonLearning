time = 0

print("")
print("*****************")
print("TCH PARKING CAR")
print("1. Add 30 min")
print("2. Show time")
print("3. Exit")
print("*****************")
print("")

choose = input("Choose an option between 1 and 3: ")

while choose != "3":

    if choose == "1":
        time += 30
        print("30 min added to your wallet.")
    elif choose == "2":
        print(f"Time: {time} min")
    else:
        print("Invalid option")

    choose = input("Choose an option between 1 and 3: ")

print("Good bye!")
