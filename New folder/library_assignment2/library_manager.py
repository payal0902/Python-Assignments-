# ==========================================
# ASSIGNMENT 2 - LIBRARY MANAGEMENT SYSTEM
# Fresh Code | Beginner Friendly
# ==========================================

books = {}
borrowed = {}

def pause():
    input("\nPress Enter to continue...")

def add_book():
    print("\n--- ADD BOOK ---")
    book_id = input("Book ID: ")
    title = input("Book Title: ")
    author = input("Author Name: ")
    copies = int(input("Number of Copies: "))

    if book_id in books:
        books[book_id]["copies"] += copies
        print("Book already exists. Copies updated.")
    else:
        books[book_id] = {
            "title": title,
            "author": author,
            "copies": copies
        }
        print("Book added successfully!")

def view_books():
    print("\n--- ALL BOOKS ---")

    if not books:
        print("No books available.")
        return

    print("ID\tTitle\t\tAuthor\t\tCopies")
    print("-"*40)
    for bid, data in books.items():
        print(f"{bid}\t{data['title']}\t{data['author']}\t{data['copies']}")

def search_book():
    print("\n--- SEARCH BOOK ---")
    keyword = input("Enter Book ID or Title: ").lower()

    found = False
    for bid, data in books.items():
        if keyword in bid.lower() or keyword in data["title"].lower():
            print(f"{bid} - {data['title']} by {data['author']} ({data['copies']} copies)")
            found = True

    if not found:
        print("No matching book found.")

def borrow_book():
    print("\n--- BORROW BOOK ---")
    student = input("Student Name: ")
    book_id = input("Book ID: ")

    if book_id not in books:
        print("Book not found.")
        return

    if books[book_id]["copies"] <= 0:
        print("No copies available.")
        return

    books[book_id]["copies"] -= 1
    borrowed.setdefault(student, []).append(book_id)
    print("Book borrowed successfully!")

def return_book():
    print("\n--- RETURN BOOK ---")
    student = input("Student Name: ")

    if student not in borrowed or not borrowed[student]:
        print("No record found.")
        return

    print("Borrowed books:", borrowed[student])
    book_id = input("Book ID to return: ")

    if book_id not in borrowed[student]:
        print("Invalid book ID.")
        return

    borrowed[student].remove(book_id)
    books[book_id]["copies"] += 1
    print("Book returned successfully!")

def view_borrowed():
    print("\n--- BORROWED BOOKS ---")
    if not borrowed:
        print("No borrowed records.")
        return

    for student, book_list in borrowed.items():
        print(f"{student} -> {', '.join(book_list)}")

def main_menu():
    while True:
        print("\n===== LIBRARY MENU =====")
        print("1. Add Book")
        print("2. View All Books")
        print("3. Search Book")
        print("4. Borrow Book")
        print("5. Return Book")
        print("6. View Borrowed Books")
        print("0. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_book()
        elif choice == "2":
            view_books()
        elif choice == "3":
            search_book()
        elif choice == "4":
            borrow_book()
        elif choice == "5":
            return_book()
        elif choice == "6":
            view_borrowed()
        elif choice == "0":
            print("Exiting program...")
            break
        else:
            print("Invalid choice!")

        pause()

print("Welcome to Library Management System")
main_menu()
