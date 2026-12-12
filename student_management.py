"""
Student Record Management System
Module 2: Functions, Files & Exception Handling

Features:
- Create, read, update and delete student records (CRUD)
- Store records in a JSON file
- Validate user input and handle common errors
"""

import json
from pathlib import Path

DATA_FILE = Path("students.json")


def load_students():
    """Load student records from JSON. Return an empty list if no file exists yet."""
    if not DATA_FILE.exists():
        return []
    try:
        with DATA_FILE.open("r", encoding="utf-8") as file:
            data = json.load(file)
            if not isinstance(data, list):
                raise ValueError("The JSON data must contain a list of students.")
            return data
    except json.JSONDecodeError:
        print("Warning: students.json is not valid JSON. Starting with an empty list.")
        return []


def save_students(students):
    """Save all student records to JSON."""
    with DATA_FILE.open("w", encoding="utf-8") as file:
        json.dump(students, file, indent=4)


def get_non_empty(prompt):
    """Ask until the user enters a non-empty value."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This field cannot be empty.")


def add_student(students):
    """Create a new student record."""
    student_id = get_non_empty("Enter student ID: ")
    if any(student["id"] == student_id for student in students):
        print("A student with this ID already exists.")
        return
    name = get_non_empty("Enter student name: ")
    department = get_non_empty("Enter department: ")
    try:
        age = int(input("Enter age: "))
        if age <= 0:
            raise ValueError("Age must be positive.")
    except ValueError:
        print("Invalid age. Please enter a positive whole number.")
        return

    students.append({
        "id": student_id,
        "name": name,
        "department": department,
        "age": age
    })
    save_students(students)
    print("Student added successfully.")


def view_students(students):
    """Read and display all student records."""
    if not students:
        print("No student records found.")
        return
    print("\n--- STUDENT RECORDS ---")
    for student in students:
        print(
            f"ID: {student['id']} | Name: {student['name']} | "
            f"Department: {student['department']} | Age: {student['age']}"
        )


def search_student(students):
    """Find one student by ID."""
    student_id = get_non_empty("Enter student ID to search: ")
    student = next((item for item in students if item["id"] == student_id), None)
    if student:
        print("Record found:", student)
    else:
        print("Student not found.")


def update_student(students):
    """Update a student's name, department or age."""
    student_id = get_non_empty("Enter student ID to update: ")
    student = next((item for item in students if item["id"] == student_id), None)
    if not student:
        print("Student not found.")
        return

    print("Press Enter to keep the current value.")
    name = input(f"Name [{student['name']}]: ").strip()
    department = input(f"Department [{student['department']}]: ").strip()
    age_text = input(f"Age [{student['age']}]: ").strip()

    if name:
        student["name"] = name
    if department:
        student["department"] = department
    if age_text:
        try:
            age = int(age_text)
            if age <= 0:
                raise ValueError
            student["age"] = age
        except ValueError:
            print("Invalid age. Update cancelled.")
            return

    save_students(students)
    print("Student updated successfully.")


def delete_student(students):
    """Delete a student record by ID."""
    student_id = get_non_empty("Enter student ID to delete: ")
    for index, student in enumerate(students):
        if student["id"] == student_id:
            del students[index]
            save_students(students)
            print("Student deleted successfully.")
            return
    print("Student not found.")


def main():
    """Run the menu-driven application."""
    students = load_students()

    while True:
        print("\n===== STUDENT RECORD MANAGEMENT =====")
        print("1. Add student")
        print("2. View all students")
        print("3. Search student")
        print("4. Update student")
        print("5. Delete student")
        print("6. Exit")

        choice = input("Choose an option (1-6): ").strip()

        try:
            if choice == "1":
                add_student(students)
            elif choice == "2":
                view_students(students)
            elif choice == "3":
                search_student(students)
            elif choice == "4":
                update_student(students)
            elif choice == "5":
                delete_student(students)
            elif choice == "6":
                print("Thank you for using the Student Record Management System.")
                break
            else:
                print("Invalid choice. Please select 1 to 6.")
        except (OSError, KeyError, TypeError) as error:
            print(f"An error occurred: {error}")


if __name__ == "__main__":
    main()
