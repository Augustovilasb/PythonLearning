# asking the number of terms the user wants
number_terms = int(input("Enter the number of terms: "))

# Variables a and b starting at 1, because a fibonacci sequence starts at 1
a, b = 1, 1

# While the number of terms is lower than 1, ask again
while number_terms < 1:
    print("Please, try again, at least '1': ")
    number_terms = int(input("Enter the number of terms: "))

print("Fibonacci sequence!")

# The for counting the number of times (terms) it needs to run
# If the term is 10, it will run 10 times
for count in range(number_terms):
    # Showing A
    print(a)
    # Saving the next value for b on variable B2
    b2 = a + b
    # Saving the previous B on A
    a = b
    # Saving the new value of B from B2
    b = b2
