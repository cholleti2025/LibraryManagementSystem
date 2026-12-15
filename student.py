
class Students:
    def __init__(self, student_id, name, email, phone):
        self.student_id = student_id
        self.name = name
        self.email = email
        self.phone = phone

    def display(self):
        print(self.student_id, self.name, self.email, self.phone)
