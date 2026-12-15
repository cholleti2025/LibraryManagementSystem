
class Transactions:
    def __init__(
        self,
        transaction_id,
        book_id,
        student_id,
        issue_date,
        due_date,
        return_date,
        status,
        fine,
        fine_paid,
        payment_status,
        payment_method
    ):
        self.transaction_id = transaction_id
        self.book_id = book_id
        self.student_id = student_id
        self.issue_date = issue_date
        self.due_date = due_date
        self.return_date = return_date
        self.status = status
        self.fine = fine
        self.fine_paid = fine_paid
        self.payment_status = payment_status
        self.payment_method = payment_method

    def display(self):
        print(
            self.transaction_id,
            self.book_id,
            self.student_id,
            self.issue_date,
            self.due_date,
            self.return_date,
            self.status,
            self.fine,
            self.fine_paid,
            self.payment_status,
            self.payment_method
        )
