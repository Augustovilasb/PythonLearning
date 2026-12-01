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
                specific_delay = int(input("Which one would u like to remove?"))
                print(f"Removing the delay {specific_delay}...")
                delays.remove(delays[specific_delay - 1])

            elif remove == "3":
                print(delays)
                print("Removing...")
                delays.clear()
                print("Empty list...")
                print(delays)

            remove = input("Choose which one would u like to remove: ")

    elif user_choose == "3":
        print("Showing the delays...")

        print("")
        print(f"{'Bus':<12}{'Delay':<6}")
        print("-"*30)

        for row in delays:
            print(f"{row[0]:<12}{row[1]:<6}")
        print("")

    elif user_choose == "4":

        if len(delays) == 0:
            print("No delays recorded.")

        else:
            minutes = []
            total = 0
            above = 0

            for row in delays:
                minutes.append(row[1])
                total += row[1]

            avg = total / len(minutes)

            for minute in minutes:
                if minute > avg:
                    above += 1

            print("")
            print(f"Average delay: {avg:.2f} min")
            print(f"Longest delay: {max(minutes)} min")
            print(f"Shortest delay: {min(minutes)} min")
            print(f"Above average: {above}")
            print("")

    else:
        print("Invalid option.")

    user_choose = input("Please, pick an option between 1 and 5: ")

print("Goodbye!")