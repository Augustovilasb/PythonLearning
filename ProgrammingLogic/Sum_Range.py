# Exercise 1: Adding up all numbers from 1000 to 1500

# 'number' is the current value, starting as 1000
number = 1000
# 'sum_total' where I keep the numbers, starting as 0
sum_total = 0

# While the number is 1500 or lower
while number <= 1500:
    # Adding the current value to the total on 'sum_total'
    sum_total += number
    # To move on to the next number, simple adding value 1 to the start value
    number += 1
print(sum_total)