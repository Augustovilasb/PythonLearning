delays = []
delay = 0

print("")
print("*"*5,"DELAY TRACKER","*"*5)
print("1. Add a delay")
print("2. Remove a delay")
print("3. Show all delays")
print("4. Show statistics")
print("5. Exit")
print("*"*25)

user_choose = input("Pick an option: ")

while not user_choose == "5":

    if user_choose == "1":
        print("")
        print("Adding a delay...")
        bus = input("Enter the bus number(name): ")
        delay = input("Enter the delay in minutes (0-120): ")

        while not delay.isdigit() or int(delay) < 0 or int(delay) > 120:
            delay = input("Invalid input, please, enter the delay in minutes (0-120): ")

        delay = int(delay)
        delays.append([bus, delay])

    elif user_choose == "2":
        print("1. Last delay?")
        print("2. Specific delay?")
        print("3. All delays?")
        print("4. Return")
        remove = input("Choose which one would u like to remove: ")

        while not remove == "4":

            if remove == "1":
                print(delays)
                print("Removing the last delay only...")
                delays.pop()
                print(delays)

            elif remove == "2":
                print(delays)
                # FIX: int() because an index has to be a number
                specific_delay = int(input("Which one would u like to remove?"))
                print(f"Removing the delay {specific_delay}...")
                # FIX: closed the ( and -1 because the list starts at 0
                delays.remove(delays[specific_delay - 1])

            elif remove == "3":
                print(delays)
                print("Removing...")
                # FIX: clear() empties the whole list
                delays.clear()
                print("Empty list...")
                print(delays)

            # FIX: ask again at the end, otherwise this loop never stops
            remove = input("Choose which one would u like to remove: ")

    elif user_choose == "3":
        print("Showing the delays...")

        # FIX: header outside the for, so it shows only once
        print("")
        print(f"{'Bus':<12}{'Delay':<6}")
        print("-"*30)

        for row in delays:
            # FIX: row[0] and row[1] instead of delays[0] and delays[1]
            print(f"{row[0]:<12}{row[1]:<6}")
        print("")

    elif user_choose == "4":
        minutes = []

        for row in delays:
            minutes.append(row[1])
        print(minutes)

    # FIX: removed the loose "choose = input(...)" line that was here
    user_choose = input("Please, pick an option between 1 and 5: ")