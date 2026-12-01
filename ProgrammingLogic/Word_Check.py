word = input("Enter a word: ")
vowels = "aeiou"

countv = 0
countc = 0

vowels_list = []
consonantes_list = []

reverse_word = ""

for i in word:
    if vowels.__contains__(i):
        countv += 1
        vowels_list.append(i)
    else:
        countc += 1
        consonantes_list.append(i)

    reverse_word = i + reverse_word

print(countv)
print(vowels_list)
print(countc)
print(consonantes_list)
print(reverse_word)
