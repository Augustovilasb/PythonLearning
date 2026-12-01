# Exercise 5: user types a sentence, the program counts the spaces and the word

# user input
msg = input("Enter the message: ")
# 'space' counts how many spaces the sentence has, starting as 0
space = 0
# 'index' is the position of the current letter of the string, starting at 0 (the first letter)
index = 0

# While the index is inside the string
while index < len(msg):
    # if the letter in this position is a space
    if msg[index] == " ":
        # the program add a value of 1 on the variable 'space'
        space += 1
    # the index variable is where we move up to the next letter inside the string
    index += 1

# Calculating the numbers of words
# ex: 0 space = 1 word
# ex: 1 space = 2 words
# ex: 2 spaces = 3 words
words = space + 1

print(f"Number of spaces: {space}")
print(f"Number of words: {words}")