# Exercise 3: user types a limit, the program sums the odd and even numbers

# 'odd_total' where will keep the sum of the odd numbers, starting as 0
odd_total = 0
# 'even_total' where will keep the sum of the even numbers, starting as 0
even_total = 0
# 'count' is the current value, going from 0 up to limit
count = 0

# user input
limit = int(input("Enter a number: "))

# While the value 'count' is lower or equal than the user input 'limit'
while count <= limit:

    # If the remainder by 2 is 0, the number is even
    if count % 2 == 0:
        # If the number is even, sum the value of 'count'
        even_total += count
        # Here is where I add a value of 1, while the count is <= the limit
        count += 1
    # Else, the number is odd
    else:
        # If the number is odd, adding a value of 'count'
        odd_total += count
        # Here is where I add a value of 1, while the count is <= the limit
        count += 1

print(f"Sum of Odd numbers: {odd_total}")
print(f"Sum of Even numbers: {even_total}")