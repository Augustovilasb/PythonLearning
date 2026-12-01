num_books = input("How many books (Between 1 and 5? ")
books = []

while not num_books.isdigit() or int(num_books) < 1 or 5 < int(num_books):
    num_books = input("How many books (Between 1 and 5? ")

num_books = int(num_books)

for i in range(0, num_books):
    book_name = input("Enter the book name: ").title()
    book_num_pages = int(input(f"Enter the number of pages of {book_name}: "))
    books.append([book_name, book_num_pages])

print(f"{'Title':<15}{'Pages':<15}")
print("-"*20)

for book in books:
    print(f"{book[0]:<15}{book[1]:<15}")
