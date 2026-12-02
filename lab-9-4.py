# Lab 9 - Exercise 4
# Class Book with title, author, is_available, and methods to borrow, return and display info of the book.

class Book:
    def __init__(self, title, author, is_available=True):
        self.title = title
        self.author = author
        self.is_available = is_available

    def books(self):
        return self.title, self.author, self.is_available

    def borrow(self):
        if self.is_available:
            self.is_available = False
            print(f"You have borrowed '{self.title}' by {self.author}.")
        else:
            print(f"Sorry, '{self.title}' is currently not available.")

    def return_book(self):
        if not self.is_available:
            self.is_available = True
            print(f"You have returned '{self.title}' by {self.author}.")
        else:
            print(f"'{self.title}' was not borrowed.")

    def display_info(self):
        print(f"Title: {self.title}")
        print(f"Author: {self.author}")
        print(f"Available: {'Yes' if self.is_available else 'No'}")

# Class Library with a list of books and methods to add, remove and display books in the library.
class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)
        print(f"Added '{book.title}' by {book.author} to the Library.")

    def remove_book(self, book):
        if book in self.books:
            self.books.remove(book)
            print(f"Removed '{book.title}' by {book.author} from the Library.")
        else:
            print(f"'{book.title}' is not in the Library.")

    def display_books(self):
        if not self.books:
            print("No books in the Library.")
        else:
            print("Books in the Library:")
            for book in self.books:
                book.display_info()
                print()

# Example to test the Book class
book_1 = Book("1984", "George Orwell")
book_2 = Book("To Kill a Mockingbird", "Harper Lee", False)
book_3 = Book("The Great Gatsby", "F. Scott Fitzgerald")

library = Library()
library.add_book(book_1)
library.add_book(book_2)
library.add_book(book_3)

def list_books():
    library.display_books()

def main():
    list_books()
    while True:
        print("Please choose an option:")
        print("1. Borrow a Book")
        print("2. Return a Book")
        print("3. List Available Books")
        print("4. Add a Book")
        print("5. Exit")
        choice = input("Enter your choice: ")
        if choice == '1':
            title = input("Enter the title of the book you want to borrow: ")
            for book in library.books:
                if book.title.lower() == title.lower():
                    book.borrow()
                    break
            else:
                print(f"Book '{title}' not found.")
        elif choice == '2':
            title = input("Enter the title of the book you want to return: ")
            for book in library.books:
                if book.title.lower() == title.lower():
                    book.return_book()
                    break
            else:
                print(f"Book '{title}' not found.")
        elif choice == '3':
            library.display_books()
        elif choice == '4':
            title = input("Enter the title of the book you want to add: ")
            author = input("Enter the author of the book you want to add: ")
            new_book = Book(title, author)
            library.add_book(new_book)
        elif choice == '5':
            print("Exiting the library system. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()