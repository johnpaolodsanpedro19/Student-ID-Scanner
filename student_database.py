import os
import sqlite3

# Always use the students.db that sits next to this file,
# no matter which folder the program is run from.
DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "students.db")


def connect_to_database():
    # The database is saved in a file called students.db
    print(f"Using database: {DB_PATH}")
    return sqlite3.connect(DB_PATH)


def create_table(connection):
    connection.execute(
        """
        CREATE TABLE IF NOT EXISTS students (
            student_id TEXT PRIMARY KEY,
            first_name TEXT NOT NULL,
            last_name TEXT NOT NULL,
            course_section TEXT NOT NULL
        )
        """
    )
    connection.commit()


def student_exists(connection, student_id):
    cursor = connection.execute(
        "SELECT * FROM students WHERE student_id = ?", (student_id,)
    )
    return cursor.fetchone() is not None


def save_student(connection, student_id, first_name, last_name, course_section):
    connection.execute(
        "INSERT INTO students VALUES (?, ?, ?, ?)",
        (student_id, first_name, last_name, course_section),
    )
    connection.commit()


def get_students(connection):
    cursor = connection.execute("SELECT * FROM students ORDER BY student_id")
    return cursor.fetchall()
