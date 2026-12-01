class_list = []
attendees_list = []
most_attendees = 0
name = ""
total = 0
count = 0

classes = input("How many classes today: ")

while not classes.isdigit() or  2 > int(classes) or 8 < int(classes):
    classes = input("How many classes today: ")

classes =  int(classes)

for I in range(0, classes, 1):

    class_name = input("Name class: ").title()
    while class_name.replace(" ","").isdigit():
        class_name = input("Name class: ").title()

    number_attendees = input("How many attendees: ")
    while not number_attendees.isdigit() or  0 > int(number_attendees) or 30 < int(number_attendees):
        number_attendees = input("How many attendees: ")

    number_attendees = int(number_attendees)

    total += number_attendees

    class_list.append([class_name, number_attendees])
    attendees_list.append(number_attendees)

    if number_attendees > most_attendees:
        name = class_name
        most_attendees = number_attendees

print("")
print(f"{'Class':<12}{'Attendees':<12}")
print("-"*25)

for gym_class in class_list:
    print(f"{gym_class[0]:<12}{gym_class[1]:<12}")

print("")
print(f"{'Popular':<12}{'Attendees':<12}")
print("-"*25)
print(f"{name:<12}{most_attendees:<12}")

avg = total / classes
avg = round(avg, 2)

for i in attendees_list:
    if i < avg:
        count += 1

print("")
print(f"{'Gym TCH':<12}{'Avg attendees: ':<6}{avg:<6}")
print(f"{'Gym TCH':<12}{'Class below avg: ':<6}{count:<6}")
print("-"*25)