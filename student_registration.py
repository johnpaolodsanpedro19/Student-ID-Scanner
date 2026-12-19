import re

from student_database import (
    connect_to_database,
    create_table,
    get_students,
    save_student,
    student_exists,
)


def register_student(connection):
    print("\n--- Register Student ---")
    student_id = input("Student ID (20xx-#####-MN-0): ").strip()
    first_name = input("First name: ").strip()
    last_name = input("Last name: ").strip()
    course_section = input("Course and section (e.g., BSCPE 2-1): ").strip()

    # Make sure nothing is empty
    if student_id == "" or first_name == "" or last_name == "" or course_section == "":
        print("Please fill in all fields.")
        return

    # Check the student ID format, like 2024-12345-MN-0
    if not re.fullmatch(r"20\d{2}-\d{5}-MN-0", student_id):
        print("Invalid student ID. Use the format 20xx-#####-MN-0.")
        return

    # Check if the student ID was already used
    if student_exists(connection, student_id):
        print("This student ID is already registered.")
        return

    save_student(connection, student_id, first_name, last_name, course_section)
    print("Student registered successfully.")


def show_students(connection):
    students = get_students(connection)

    print("\n--- Registered Students ---")
    if len(students) == 0:
        print("No students are registered yet.")
        return

    for student_id, first_name, last_name, course_section in students:
        print(f"{student_id} | {first_name} {last_name} | {course_section}")


def main():
    connection = connect_to_database()
    create_table(connection)

    while True:
        print("\n=== Student Registration ===")
        print("1. Register Student")
        print("2. View Students")
        print("3. Exit")
        choice = input("Choose an option (1-3): ")

        if choice == "1":
            register_student(connection)
        elif choice == "2":
            show_students(connection)
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")

    connection.close()


main()
