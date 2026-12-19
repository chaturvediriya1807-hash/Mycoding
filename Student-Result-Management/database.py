import sqlite3

def create_connection():
    conn = sqlite3.connect("students.db")
    return conn


def create_table():
    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        marks INTEGER NOT NULL
    )
    """)

    conn.commit()
    conn.close()

    print("Student table ready!")


def add_student():
    conn = create_connection()
    cursor = conn.cursor()

    print("\n--- Add Student ---")

    student_id = int(input("Enter Student ID: "))
    student_name = input("Enter Student Name: ")
    student_marks = int(input("Enter Student Marks: "))

    if student_marks < 0 or student_marks > 100:
        print("Invalid marks!")
    else:
        try:
            cursor.execute(
                "INSERT INTO students (id, name, marks) VALUES (?, ?, ?)",
                (student_id, student_name, student_marks)
            )

            conn.commit()
            print("Student added successfully!")

        except sqlite3.IntegrityError:
            print("Student ID already exists!")

            def view_students():
    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students")
    records = cursor.fetchall()

    if len(records) == 0:
        print("No students found!")
    else:
        print("\n--- All Students ---")

        for student in records:
            print("ID:", student[0])
            print("Name:", student[1])
            print("Marks:", student[2])


    conn.close()