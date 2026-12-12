
class Library:

    def __init__(self):
        self.books = []

    # Method to add books
    def add_book(self):
        book_id = int(input("Enter Book ID: "))
        book_name = input("Enter Book Name: ")
        author = input("Enter Author Name: ")

        book = {
            "id": book_id,
            "name": book_name,
            "author": author,
            "status": "Available"
        }

        self.books.append(book)
        print("\nBook added successfully!")

    # Method to display all books
    def display_books(self):
        if len(self.books) == 0:
            print("\nNo books available in the library.")
        else:
            print("\n----- LIBRARY BOOKS -----")

            for book in self.books:
                print("Book ID:", book["id"])
                print("Book Name:", book["name"])
                print("Author:", book["author"])
                print("Status:", book["status"])
                print("------------------------")

    # Method to search for a book
    def search_book(self):
        book_id = int(input("Enter Book ID to search: "))

        for book in self.books:
            if book["id"] == book_id:
                print("\nBook Found!")
                print("Book Name:", book["name"])
                print("Author:", book["author"])
                print("Status:", book["status"])
                return

        print("\nBook not found!")

    # Method to issue a book
    def issue_book(self):
        book_id = int(input("Enter Book ID to issue: "))

        for book in self.books:
            if book["id"] == book_id:
                if book["status"] == "Available":
                    book["status"] = "Issued"
                    print("\nBook issued successfully!")
                else:
                    print("\nBook is already issued!")
                return

        print("\nBook not found!")

    # Method to return a book
    def return_book(self):
        book_id = int(input("Enter Book ID to return: "))

        for book in self.books:
            if book["id"] == book_id:
                if book["status"] == "Issued":
                    book["status"] = "Available"
                    print("\nBook returned successfully!")
                else:
                    print("\nThis book was not issued!")
                return

        print("\nBook not found!")


# Main program
library = Library()

while True:

    print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
    print("1. Add Book")
    print("2. Display Books")
    print("3. Search Book")
    print("4. Issue Book")
    print("5. Return Book")
    print("6. Exit")

    choice = int(input("\nEnter your choice: "))

    if choice == 1:
        library.add_book()

    elif choice == 2:
        library.display_books()

    elif choice == 3:
        library.search_book()

    elif choice == 4:
        library.issue_book()

    elif choice == 5:
        library.return_book()

    elif choice == 6:
        print("\nThank you for using Library Management System!")
        break

    else:
        print("\nInvalid choice! Please try again.")
