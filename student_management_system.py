

import sqlite3
import os

# ---------------------------------------------------------
# DATABASE SETUP
# ---------------------------------------------------------

DB_FOLDER = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(DB_FOLDER, "students.db")


def get_connection():
    """Naya database connection return karta hai."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row  # rows ko dict jaise access karne ke liye
    return conn


def init_db():
    """Agar 'students' table exist nahi karti, to create kar deta hai."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            roll_number TEXT NOT NULL UNIQUE,
            marks INTEGER NOT NULL
        )
    """)
    conn.commit()
    conn.close()


# ---------------------------------------------------------
# STUDENT CLASS (SQL based CRUD)
# ---------------------------------------------------------

class Student:

    def __init__(self, name, roll_number, marks, id=None):
        self.id = id
        self.name = name
        self.roll_number = roll_number
        self.marks = marks

    def show_details(self):
        print(f"\nStudent Details")
        print(f"ID: {self.id}")
        print(f"Name: {self.name}")
        print(f"Roll Number: {self.roll_number}")
        print(f"Marks: {self.marks}")

    # ---------------- CREATE ----------------
    @classmethod
    def add_students(cls):
        name = input("Enter student name: ")
        roll = input("Enter student roll number: ")
        marks = int(input("Enter student marks: "))

        conn = get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute(
                "INSERT INTO students (name, roll_number, marks) VALUES (?, ?, ?)",
                (name, roll, marks)
            )
            conn.commit()
            print(f"Student {name} added successfully!")
        except sqlite3.IntegrityError:
            print(f"Error: Roll number '{roll}' already exists.")
        finally:
            conn.close()

    # ---------------- READ (single student by roll) ----------------
    @classmethod
    def find_student_by_roll(cls, roll):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM students WHERE roll_number = ?", (roll,))
        row = cursor.fetchone()
        conn.close()

        if row:
            return cls(row["name"], row["roll_number"], row["marks"], row["id"])
        return None

    # ---------------- READ (all students) ----------------
    @classmethod
    def show_all_students(cls):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM students")
        rows = cursor.fetchall()
        conn.close()

        if not rows:
            print("No students found.")
            return

        for row in rows:
            student = cls(row["name"], row["roll_number"], row["marks"], row["id"])
            student.show_details()

    # ---------------- UPDATE ----------------
    @classmethod
    def update_student_marks(cls):
        roll = input("Enter student roll number to update marks: ")
        student = cls.find_student_by_roll(roll)

        if student:
            new_marks = int(input("Enter new marks: "))
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute(
                "UPDATE students SET marks = ? WHERE roll_number = ?",
                (new_marks, roll)
            )
            conn.commit()
            conn.close()
            print(f"Marks updated successfully for {student.name}.")
        else:
            print("Student not found.")

    # ---------------- DELETE ----------------
    @classmethod
    def delete_student(cls):
        roll = input("Enter student roll number to delete: ")
        student = cls.find_student_by_roll(roll)

        if student:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("DELETE FROM students WHERE roll_number = ?", (roll,))
            conn.commit()
            conn.close()
            print(f"Student {student.name} deleted successfully.")
        else:
            print("Student not found.")


# ---------------------------------------------------------
# MENU
# ---------------------------------------------------------

def menu():
    init_db()  # ensure table exists before anything else

    while True:
        print("\n ===================== Student Management System=====================")
        print("\n 1. Add Student")
        print("\n 2. Update Marks")
        print("\n 3. Show All Students")
        print("\n 4. Delete Student")
        print("\n 5. Find Student by Roll Number")
        print("\n 6. Exit\n")
        choice = input("Enter your option(1-6): ")

        if choice == '1':
            Student.add_students()
        elif choice == '2':
            Student.update_student_marks()
        elif choice == '3':
            Student.show_all_students()
        elif choice == '4':
            Student.delete_student()
        elif choice == '5':
            roll = input("Enter roll number to search: ")
            student = Student.find_student_by_roll(roll)
            if student:
                student.show_details()
            else:
                print("Student not found.")
        elif choice == '6':
            print("Exiting Student Management System. GoodBye!")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    menu()
