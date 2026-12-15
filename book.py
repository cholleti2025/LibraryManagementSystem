class Books:
    def __init__(self, book_id, title, author, category, quantity, available):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.category = category
        self.quantity = quantity
        self.available = available

    def __str__(self):
        return f"{self.book_id}, {self.title}, {self.author}, {self.category}, {self.quantity}, {self.available}"