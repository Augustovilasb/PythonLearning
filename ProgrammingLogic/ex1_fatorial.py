num = int(input("give a number: "))
total = 1

for i in range(num,0,-1):
    if i == 1:
        print(i, end = "")
    else:
        total *= i
        print(i, end = " x ")
print(" = {0:<3}".format(total))