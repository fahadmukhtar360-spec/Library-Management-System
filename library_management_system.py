import csv
from datetime import datetime


class Book:
    def __init__(self, book_id, title, author, category):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.category = category
        self.available = True

    def to_dict(self):
        return {
            "Book ID": self.book_id,
            "Title": self.title,
            "Author": self.author,
            "Category": self.category,
            "Available": self.available
        }


class Library:
    FILE_NAME = "library_books.csv"

    def __init__(self):
        self.books = []
        self.load_books()

    def load_books(self):
        try:
            with open(self.FILE_NAME, "r", newline="", encoding="utf-8") as file:
                reader = csv.DictReader(file)
                for row in reader:
                    book = Book(
                        row["Book ID"],
                        row["Title"],
                        row["Author"],
                        row["Category"]
                    )
                    book.available = row["Available"].lower() == "true"
                    self.books.append(book)
        except FileNotFoundError:
            # The file will be created when the first book is added.
            pass
        except (OSError, KeyError):
            print("Could not read the library file. Starting with an empty library.")

    def save_books(self):
        try:
            with open(self.FILE_NAME, "w", newline="", encoding="utf-8") as file:
                fieldnames = ["Book ID", "Title", "Author", "Category", "Available"]
                writer = csv.DictWriter(file, fieldnames=fieldnames)
                writer.writeheader()

                for book in self.books:
                    writer.writerow(book.to_dict())
        except OSError:
            print("Error: Could not save library data.")

    def add_book(self):
        print("\n--- Add Book ---")

        book_id = input("Enter Book ID: ").strip()

        if not book_id:
            print("Book ID cannot be empty.")
            return

        for book in self.books:
            if book.book_id.lower() == book_id.lower():
                print("A book with this ID already exists.")
                return

        title = input("Enter Book Title: ").strip()
        author = input("Enter Author: ").strip()
        category = input("Enter Category: ").strip()

        if not title or not author or not category:
            print("Title, author, and category cannot be empty.")
            return

        self.books.append(Book(book_id, title, author, category))
        self.save_books()
        print("Book added successfully!")

    def view_books(self):
        print("\n--- All Books ---")

        if not self.books:
            print("No books found.")
            return

        for book in self.books:
            status = "Available" if book.available else "Borrowed"
            print("-" * 40)
            print("ID:", book.book_id)
            print("Title:", book.title)
            print("Author:", book.author)
            print("Category:", book.category)
            print("Status:", status)

    def search_book(self):
        print("\n--- Search Book ---")
        keyword = input("Enter book ID, title, or author: ").strip().lower()

        if not keyword:
            print("Search cannot be empty.")
            return

        found = False

        for book in self.books:
            if (
                keyword in book.book_id.lower()
                or keyword in book.title.lower()
                or keyword in book.author.lower()
            ):
                status = "Available" if book.available else "Borrowed"
                print("-" * 40)
                print("ID:", book.book_id)
                print("Title:", book.title)
                print("Author:", book.author)
                print("Category:", book.category)
                print("Status:", status)
                found = True

        if not found:
            print("No matching book found.")

    def borrow_book(self):
        print("\n--- Borrow Book ---")
        book_id = input("Enter Book ID: ").strip()

        for book in self.books:
            if book.book_id.lower() == book_id.lower():
                if not book.available:
                    print("This book is already borrowed.")
                    return

                book.available = False
                self.save_books()
                print("Book borrowed successfully!")
                return

        print("Book not found.")

    def return_book(self):
        print("\n--- Return Book ---")
        book_id = input("Enter Book ID: ").strip()

        for book in self.books:
            if book.book_id.lower() == book_id.lower():
                if book.available:
                    print("This book is already available.")
                    return

                book.available = True
                self.save_books()
                print("Book returned successfully!")
                return

        print("Book not found.")

    def delete_book(self):
        print("\n--- Delete Book ---")
        book_id = input("Enter Book ID: ").strip()

        for book in self.books:
            if book.book_id.lower() == book_id.lower():
                if not book.available:
                    print("You cannot delete a borrowed book.")
                    return

                self.books.remove(book)
                self.save_books()
                print("Book deleted successfully!")
                return

        print("Book not found.")

    def statistics(self):
        print("\n--- Library Statistics ---")

        total = len(self.books)
        available = sum(book.available for book in self.books)
        borrowed = total - available

        categories = set(book.category for book in self.books)

        print("Total books:", total)
        print("Available books:", available)
        print("Borrowed books:", borrowed)
        print("Categories:", ", ".join(sorted(categories)) if categories else "None")


def main():
    library = Library()

    while True:
        print("\n" + "=" * 45)
        print("          LIBRARY MANAGEMENT SYSTEM")
        print("=" * 45)
        print("1. Add Book")
        print("2. View All Books")
        print("3. Search Book")
        print("4. Borrow Book")
        print("5. Return Book")
        print("6. Delete Book")
        print("7. Library Statistics")
        print("8. Exit")
        print("=" * 45)

        choice = input("Enter your choice (1-8): ").strip()

        if choice == "1":
            library.add_book()
        elif choice == "2":
            library.view_books()
        elif choice == "3":
            library.search_book()
        elif choice == "4":
            library.borrow_book()
        elif choice == "5":
            library.return_book()
        elif choice == "6":
            library.delete_book()
        elif choice == "7":
            library.statistics()
        elif choice == "8":
            print("Thank you for using the Library Management System!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 8.")


if __name__ == "__main__":
    main()
