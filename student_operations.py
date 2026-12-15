
from connection import create_connection
from student import Students


def add_student():
    conn = create_connection()
    cursor = conn.cursor()

    while True:
        name = input("Enter student name: ")

        if name.replace(" ", "").isalpha():
            break
        else:
            print("Invalid name! Please enter alphabets only.")
    email = input("Enter email: ")
    phone = input("Enter phone: ")

    query = """
    INSERT INTO students (name, email, phone)
    VALUES (%s, %s, %s)
    """

    cursor.execute(query, (name, email, phone))
    conn.commit()

    print("Student added successfully!")

    cursor.close()
    conn.close()


def view_students():
    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students")
    records = cursor.fetchall()

    for record in records:
        student = Students(*record)
        student.display()

    cursor.close()
    conn.close()


def search_student():
    conn = create_connection()
    cursor = conn.cursor()

    student_id = int(input("Enter student ID: "))

    cursor.execute(
        "SELECT * FROM students WHERE student_id = %s",
        (student_id,)
    )

    record = cursor.fetchone()

    if record:
        student = Students(*record)
        student.display()
    else:
        print("Student not found!")

    cursor.close()
    conn.close()


def update_student():
    conn = create_connection()
    cursor = conn.cursor()

    student_id = int(input("Enter student ID: "))
    name = input("Enter new name: ")
    email = input("Enter new email: ")
    phone = input("Enter new phone: ")

    query = """
    UPDATE students
    SET name = %s, email = %s, phone = %s
    WHERE student_id = %s
    """

    cursor.execute(query, (name, email, phone, student_id))
    conn.commit()

    print("Student updated successfully!" if cursor.rowcount else "Student not found!")

    cursor.close()
    conn.close()


def delete_student():
    conn = create_connection()
    cursor = conn.cursor()

    student_id = int(input("Enter student ID: "))

    cursor.execute(
        "DELETE FROM students WHERE student_id = %s",
        (student_id,)
    )

    conn.commit()

    print("Student deleted successfully!" if cursor.rowcount else "Student not found!")

    cursor.close()
    conn.close()
