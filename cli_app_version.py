from book import Book
library =[]

def find_book(title):
    for book in library:
        if book.title.lower() == title.lower():
            return book
    return None
while True:
    print("\n Options to choose:")
    print("\n1.Add book")
    print("2.Issue  book")
    print("3.Return book")
    print("4.Show status of all books")
    print("5.Exit")
    choice = input('Enter your choice : ')

    if choice == '1':
        title = input("Enter Title of the book: ")
        author = input("Enter author of the book: ")
        library.append(Book(title,author))
        print("Book added successfully\n")
    elif choice == '2':
        title = input("Enter the title of book to be issued: \n")
        borrower = input("Enter the name of the borrower:\n ")
        book = find_book(title)
        if book:
            if book.issue(borrower):
                print("Book successfully issued!\n")
            else:
                print("Book is already issued.\n")
        else:
            print("Book not found!\n")
    elif choice == '3':
        title = input("Enter the title of the book to be returned:\n")
        book = find_book(title)
        if book:
            if book.return_book():
                print("Book successfully returned.\n")
            else:
                print("Book is not issued.\n")
        else:
            print("Book not found!\n")
    elif choice=='4':
        print("\n all book statuses\n")
        for book in library:
           print(book.show_status())
        print(f" Total books: {Book.total_books} | Issued books: {Book.total_issued_books}\n")
    elif choice =='5':
        print("Exiting....")
        break
    else:
        print("Invalid choice")





