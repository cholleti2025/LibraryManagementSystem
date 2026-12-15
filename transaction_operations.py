
from connection import create_connection
from datetime import datetime


# 1. ISSUE BOOK
def issue_book():
    db = None
    cursor = None

    try:
        db = create_connection()
        cursor = db.cursor()

        book_id = input("Enter Book ID: ")
        student_id = input("Enter Student ID: ")

        issue_date = input("Enter Issue Date (YYYY-MM-DD): ")
        due_date = input("Enter Due Date (YYYY-MM-DD): ")

        issue = datetime.strptime(issue_date, "%Y-%m-%d").date()
        due = datetime.strptime(due_date, "%Y-%m-%d").date()

        if due < issue:
            print("Due date cannot be before issue date!")
            return

        cursor.execute(
            """
            INSERT INTO transactions
            (book_id, student_id, issue_date, due_date,
             status, fine, fine_paid, payment_status)
            VALUES (%s, %s, %s, %s, 'Issued', 0, 0, 'Not Required')
            """,
            (book_id, student_id, issue_date, due_date)
        )

        db.commit()
        print("Book issued successfully!")

    except ValueError:
        print("Invalid date! Use YYYY-MM-DD.")

    except Exception as e:
        print("Error issuing book:", e)

    finally:
        if cursor:
            cursor.close()
        if db:
            db.close()


# 2. RETURN BOOK
def return_book():
    db = None
    cursor = None

    try:
        db = create_connection()
        cursor = db.cursor()

        transaction_id = input("Enter Transaction ID: ")

        cursor.execute(
            """
            SELECT due_date, status
            FROM transactions
            WHERE transaction_id = %s
            """,
            (transaction_id,)
        )

        result = cursor.fetchone()

        if result is None:
            print("Transaction not found!")
            return

        due_date, status = result

        if status == 'Returned':
            print("Book has already been returned!")
            return

        return_date = input("Enter Return Date (YYYY-MM-DD): ")

        returned = datetime.strptime(
            return_date, "%Y-%m-%d"
        ).date()

        if isinstance(due_date, datetime):
            due = due_date.date()
        else:
            due = due_date

        if returned <= due:
            fine = 0
        else:
            late_days = (returned - due).days
            fine = late_days * 1

        payment_status = 'Unpaid' if fine > 0 else 'Not Required'

        cursor.execute(
            """
            UPDATE transactions
            SET return_date = %s,
                status = 'Returned',
                fine = %s,
                fine_paid = 0,
                payment_status = %s
            WHERE transaction_id = %s
            """,
            (return_date, fine, payment_status, transaction_id)
        )

        db.commit()

        print("Book returned successfully!")
        print("Late Fine: ₹", fine)

    except ValueError:
        print("Invalid date! Use YYYY-MM-DD.")

    except Exception as e:
        print("Error returning book:", e)

    finally:
        if cursor:
            cursor.close()
        if db:
            db.close()


# 3. VIEW TRANSACTIONS
def view_transactions():
    db = None
    cursor = None

    try:
        db = create_connection()
        cursor = db.cursor()

        cursor.execute(
            """
            SELECT transaction_id, book_id, student_id,
                   issue_date, due_date, return_date,
                   status, fine, fine_paid, payment_status
            FROM transactions
            """
        )

        records = cursor.fetchall()

        if not records:
            print("No transactions found!")
            return

        print("\n===== TRANSACTION DETAILS =====")

        for record in records:
            print("--------------------------------")
            print("Transaction ID:", record[0])
            print("Book ID:", record[1])
            print("Student ID:", record[2])
            print("Issue Date:", record[3])
            print("Due Date:", record[4])
            print("Return Date:", record[5])
            print("Status:", record[6])
            print("Fine:", record[7])
            print("Fine Paid:", record[8])
            print("Payment Status:", record[9])

    except Exception as e:
        print("Error viewing transactions:", e)

    finally:
        if cursor:
            cursor.close()
        if db:
            db.close()


# 4. PAY FINE
def pay_fine():
    db = None
    cursor = None

    try:
        db = create_connection()
        cursor = db.cursor()

        transaction_id = input("Enter Transaction ID: ")

        cursor.execute(
            """
            SELECT fine, fine_paid, payment_status
            FROM transactions
            WHERE transaction_id = %s
            """,
            (transaction_id,)
        )

        result = cursor.fetchone()

        if result is None:
            print("Transaction not found!")
            return

        fine, fine_paid, payment_status = result

        fine_paid = fine_paid if fine_paid is not None else 0

        if fine <= 0:
            print("No fine to pay!")
            return

        if payment_status == 'Paid' or fine_paid >= fine:
            print("Fine has already been paid!")
            return

        print("Fine Amount: ₹", fine)

        choice = input("Confirm payment? (yes/no): ").lower()

        if choice == 'yes':

            cursor.execute(
                """
                UPDATE transactions
                SET fine_paid = fine,
                    payment_status = 'Paid'
                WHERE transaction_id = %s
                """,
                (transaction_id,)
            )

            db.commit()

            print("Fine paid successfully!")

        else:
            print("Payment cancelled.")

    except Exception as e:
        print("Error paying fine:", e)

    finally:
        if cursor:
            cursor.close()
        if db:
            db.close()
