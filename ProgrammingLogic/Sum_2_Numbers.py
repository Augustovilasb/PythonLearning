# Exercise 2: user types 2 numbers, and the program sum them and also, the average

# 'sum_total' where I keep the numbers, starting as 0
sum_total = 0
# 'count' literally count how many times the user types an input
count = 0

# While the value 'count' is lower than 2
while count < 2:
    # Asking the user for a value
    number = int(input("Enter the first number: "))
    # Adding value 1 each time the user input a value
    count += 1
    # Adds the number to the total inside the loop
    sum_total += number
print(sum_total)

counter = count

# Calculating the average
avg = sum_total / count
print(f"{avg:.2f}")