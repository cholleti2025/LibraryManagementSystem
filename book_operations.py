
from connection import create_connection
from book import Books


# 1. Add Book
def add_book():
    title = input("Enter book title: ")
    author = input("Enter author: ")
    category = input("Enter category: ")
    quantity = int(input("Enter quantity: "))

    db = create_connection()
    cursor = db.cursor()

    query = """
    INSERT INTO books (title, author, category, quantity, available)
    VALUES (%s, %s, %s, %s, %s)
    """

    values = (title, author, category, quantity, quantity)

    cursor.execute(query, values)
    db.commit()

    print("Book added successfully!")

    cursor.close()
    db.close()


# 2. View Books
def view_books():
    db = create_connection()
    cursor = db.cursor()

    cursor.execute("SELECT * FROM books")
    records = cursor.fetchall()

    for record in records:
        book = Books(*record)
        print(book)

    cursor.close()
    db.close()

#3. Search Books
def search_book():
    db = create_connection()
    cursor = db.cursor()

    book_id = int(input("Enter Book ID: "))

    query = "SELECT * FROM books WHERE book_id = %s"
    cursor.execute(query, (book_id,))

    result = cursor.fetchone()

    if result:
        print("Book Found:", result)
    else:
        print("Book Not Found")

    cursor.close()
    db.close()

#4.Update Books
def update_book():
    db = create_connection()
    cursor = db.cursor()

    book_id = int(input("Enter Book ID to update: "))
    title = input("Enter new title: ")
    author = input("Enter new author: ")
    price = float(input("Enter new price: "))

    query = """
    UPDATE books
    SET title = %s, author = %s, price = %s
    WHERE book_id = %s
    """

    cursor.execute(query, (title, author, price, book_id))
    db.commit()

    if cursor.rowcount > 0:
        print("Book Updated Successfully")
    else:
        print("Book Not Found")

    cursor.close()
    db.close()

#5.Delete Books
def delete_book():
    db = create_connection()
    cursor = db.cursor()

    book_id = int(input("Enter Book ID to delete: "))

    query = "DELETE FROM books WHERE book_id = %s"
    cursor.execute(query, (book_id,))

    db.commit()

    if cursor.rowcount > 0:
        print("Book Deleted Successfully")
    else:
        print("Book Not Found")

    cursor.close()
    db.close()
    if __name__ == "__main__":
        search_book()