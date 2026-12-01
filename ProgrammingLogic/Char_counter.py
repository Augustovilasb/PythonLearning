# 'Sentence' and 'Char' variable
# '.lower()' makes the validation, ignoring case
sentence = input("Please, input a sentence: ").lower()
character = input("Please, the char: ").lower()
count = 0

# Validation
# While the character length is different from 1
# the program will ask for another input
while len(character) != 1:
    print("Char must be one character only")
    character = input("Please, the char: ").lower()

# For each character in the sentence
# The program will check if it's equal to the user's char
for char in sentence:
    # If it is equal, will increment + 1 on the 'count' variable
    if char == character:
        count += 1

print(f"The {character} appears {count} times in the sentence!")