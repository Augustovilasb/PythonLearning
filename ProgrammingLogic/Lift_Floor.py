floor = input("Floor pls (0 - 12): ")

while not floor.isdigit() or 0 > int(floor) or int(floor) > 12:
    floor = input("Make sure u are enter a floor between 0 and 12: ")

floor = int(floor)
print(f"Going to floor {floor}...")
