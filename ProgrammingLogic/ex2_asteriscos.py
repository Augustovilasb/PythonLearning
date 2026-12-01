rows = int(input("Numbers of rows: "))

for i in range(rows, 0,-1):
    for rows in range(i, 0, -1):
        print("*", end = "")
    print()