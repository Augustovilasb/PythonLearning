# Exercise 4: user types a value, until types a negative value, the program stops

# 'sum_total' where I keep the numbers, starting as 0
sum_total = 0
# 'count' literally count how many times the user types an input
count = 0
# The first user input, before the loop
number = int(input("Enter the first number: "))

# While the user input is bigger or equal to 0
while number >= 0:
    # 'sum_total' where we add the value of the first input (only at the first loop)
    sum_total += number
    # The second input from the user is asked if the number is bigger or equal to 0
    number = int(input("Enter the first number: "))
    # Adding value 1 for each valid number entered by the user
    count += 1

print(f"Sum of the valid numbers: {sum_total:.2f}")

# the count of times the user input is bigger than 0
# we calculate the avg, otherwise, shows a msg, 'No valid numbers entered'
# It will avoid program crashing
if count > 0:
    # We calculate the avg of the values
    # And here we use the variable count as a divisor
    avg = sum_total / count
    print(f"Average of valid numbers entered: {avg:.2f}")
else:
    print("No valid numbers entered!")