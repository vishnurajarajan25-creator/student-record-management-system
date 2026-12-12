# Module 2 - Functions, Files & Exception Handling
# Run this file with: python examples.py

# 1. Function with parameters and return value
def calculate_total(price, quantity):
    return price * quantity

print("Total:", calculate_total(100, 3))


# 2. Default parameter
def greet(name="Student"):
    print("Hello,", name)

greet()
greet("Vishnu")


# 3. Lambda function
square = lambda number: number * number
print("Square:", square(5))


# 4. List comprehension
numbers = [1, 2, 3, 4, 5, 6]
squares = [number * number for number in numbers]
even_numbers = [number for number in numbers if number % 2 == 0]
print("Squares:", squares)
print("Even numbers:", even_numbers)


# 5. Text file handling
with open("sample.txt", "w", encoding="utf-8") as file:
    file.write("Python file handling example.")

with open("sample.txt", "r", encoding="utf-8") as file:
    print("Text file:", file.read())


# 6. CSV file handling
import csv

rows = [
    ["ID", "Name", "Department"],
    ["101", "Anu", "IT"],
    ["102", "Kumar", "CSE"]
]
with open("students.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerows(rows)

with open("students.csv", "r", newline="", encoding="utf-8") as file:
    for row in csv.reader(file):
        print(row)


# 7. JSON file handling
import json

student = {"id": "101", "name": "Anu", "department": "IT"}
with open("student.json", "w", encoding="utf-8") as file:
    json.dump(student, file, indent=4)

with open("student.json", "r", encoding="utf-8") as file:
    loaded_student = json.load(file)
print("JSON data:", loaded_student)


# 8. Exception handling: try-except-finally
try:
    numerator = int(input("Enter numerator: "))
    denominator = int(input("Enter denominator: "))
    print("Result:", numerator / denominator)
except ValueError:
    print("Please enter whole numbers.")
except ZeroDivisionError:
    print("A number cannot be divided by zero.")
finally:
    print("Program finished.")


# 9. Debugging practice
# Try changing the value below to text and observe the ValueError.
try:
    mark = int("eighty")
except ValueError as error:
    print("Debug message:", error)
