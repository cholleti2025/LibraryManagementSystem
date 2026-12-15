
from book_operations import (
    add_book, view_books, search_book, update_book, delete_book
)

from student_operations import (
    add_student, view_students, search_student,
    update_student, delete_student
)

from transaction_operations import (
    issue_book, return_book, view_transactions, pay_fine
)
from transaction_operations import (
    issue_book, return_book, view_transactions, pay_fine
)

# BOOKS MENU
def books_menu():
    while True:
        print("\n===== BOOKS MENU =====")
        print("1. Add Book")
        print("2. View Books")
        print("3. Search Book")
        print("4. Update Book")
        print("5. Delete Book")
        print("6. Back to Main Menu")

        choice = input("Enter your choice: ")

        if choice == '1':
            add_book()
        elif choice == '2':
            view_books()
        elif choice == '3':
            search_book()
        elif choice == '4':
            update_book()
        elif choice == '5':
            delete_book()
        elif choice == '6':
            break
        else:
            print("Invalid choice! Try again.")


# STUDENTS MENU
def students_menu():
    while True:
        print("\n===== STUDENTS MENU =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Back to Main Menu")

        choice = input("Enter your choice: ")

        if choice == '1':
            add_student()
        elif choice == '2':
            view_students()
        elif choice == '3':
            search_student()
        elif choice == '4':
            update_student()
        elif choice == '5':
            delete_student()
        elif choice == '6':
            break
        else:
            print("Invalid choice! Try again.")


# TRANSACTIONS MENU
def transactions_menu():
    while True:
        print("\n===== TRANSACTIONS MENU =====")
        print("1. Issue Book")
        print("2. Return Book")
        print("3. View Transactions")
        print("4. Pay Fine")
        print("5. Back to Main Menu")

        choice = input("Enter your choice: ")

        if choice == '1':
            issue_book()
        elif choice == '2':
            return_book()
        elif choice == '3':
            view_transactions()
        elif choice == '4':
            pay_fine()
        elif choice == '5':
            break
        else:
            print("Invalid choice! Try again.")


# MAIN MENU
def main():
    while True:
        print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
        print("1. Books")
        print("2. Students")
        print("3. Transactions")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            books_menu()
        elif choice == '2':
            students_menu()
        elif choice == '3':
            transactions_menu()
        elif choice == '4':
            print("Thank you for using Library Management System!")
            break
        else:
            print("Invalid choice! Try again.")


if __name__ == "__main__":
    main()
