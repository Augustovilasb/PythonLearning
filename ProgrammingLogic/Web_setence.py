sentence = input("Please, input a sentence: ")

# Creating a variable which will receive the new sentence
newSentence = ""

# for each char in the sentence
# Goes through each char, and copy it to the new sentence variable
for char in sentence:
    if char == " ":
        # if it is a space, will copy it as '%20'
        newSentence += "%20"
    else:
        # if is not a space, will copy the char itself
        newSentence += char

print(newSentence)