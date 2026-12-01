food_truck_number = input("Enter the number of food trucks (2-6): ")

while not food_truck_number.isdigit() or int(food_truck_number) < 2 or int(food_truck_number) > 6:
    food_truck_number = input("Invalid. Please enter a number between 2 and 6: ")

food_truck_number = int(food_truck_number)

trucks = []
best_total = 0
best_truck = ""

for x in range(food_truck_number):
    truck_name = input("Enter the food truck name: ").title()

    while not truck_name.replace(" ","").isalpha():
        truck_name = input("Invalid name, please enter the name again: ").title()

    friday_orders = input("Enter the number of orders on Friday: ")
    while not friday_orders.isdigit():
        friday_orders = input("Invalid. Orders can't be negative or not a number. Enter Friday orders again: ")
    friday_orders = int(friday_orders)

    saturday_orders = input("Enter the number of orders on Saturday: ")
    while not saturday_orders.isdigit():
        saturday_orders = input("Invalid. Orders can't be negative or not a number. Enter Saturday orders again: ")
    saturday_orders = int(saturday_orders)

    sunday_orders = input("Enter the number of orders on Sunday: ")
    while not sunday_orders.isdigit():
        sunday_orders = input("Invalid. Orders can't be negative or not a number. Enter Sunday orders again: ")
    sunday_orders = int(sunday_orders)

    trucks.append([truck_name, friday_orders, saturday_orders, sunday_orders])

print("")
print(f"{'Truck':<12}{'Fri':<6}{'Sat':<6}{'Sun':<6}Total")
print("-"*40)
for truck in trucks:
    total = truck[1] + truck[2] + truck[3]
    print(f"{truck[0]:<12}{truck[1]:<6}{truck[2]:<6}{truck[3]:<6}{total:<6}")

    if total > best_total:
        best_total = total
        best_truck = truck[0]

print(f"Best truck: {best_truck} with {best_total} orders.")
