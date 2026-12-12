# Module 2 – Functions, Files & Exception Handling

## Project: Student Record Management System

This beginner-friendly Python command-line project demonstrates the Module 2 objectives:
- Functions, parameters and return values
- Lambda functions and list comprehensions
- File handling
- CSV and JSON formats
- Exception handling with try/except/finally
- Basic debugging
- CRUD operations: Create, Read, Update and Delete student records

## Files
- `student_management.py` – main CRUD application; saves records in `students.json`
- `examples.py` – separate practice examples for each learning objective

## Requirements
- Python 3.8 or later
- No third-party packages required

## Run the project
1. Install Python 3.8+.
2. Open this folder in VS Code or a terminal.
3. Run: `python student_management.py`
4. Choose options 1–6 from the menu.
5. Student records are saved automatically in `students.json`.

To run the topic examples, use: `python examples.py`

## Virtual environment (optional)
Create: `python -m venv .venv`
Activate on Windows PowerShell: `.venv\Scripts\Activate.ps1`
Activate on macOS/Linux: `source .venv/bin/activate`

## Test checklist
- Add a student with a unique ID.
- View all records.
- Search using an existing and a non-existing ID.
- Update a student's details.
- Delete a student.
- Try invalid age input and an invalid menu choice.
- Restart the program and confirm saved records remain available.

## GitHub submission
Create a GitHub repository named `student-record-management-system`.
Upload `student_management.py`, `examples.py`, and this README.
Run the project and test it before submitting the repository URL.
