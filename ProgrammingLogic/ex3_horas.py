num_assistantes = 3
days = 5
total_avg = 0

for i in range(1, num_assistantes + 1):
    total = 0

    for day in range(1, days + 1):
        hours =  int(input(f"Assistant {i} - Day {day} hours: "))
        total += hours
    print(f"Total hours for assistant {i}: {total}")

    avg = total / days
    if avg > 6:
        total_avg += 1

print(f"Assistant with avg above 6: {total_avg}")
