books = ["Python","Java","JSON"]

def show_books():
    print("Available Books:",books)

def issue_book(book):
    if book in books:
        books.remove(book)
        print("Book issued successfully!")
    else:
        print("Book issued to others.")

def return_book(book):
    if book not in books:
        books.append(book)
        print("Book returned successfully")
    else:
        print("Book is already available")