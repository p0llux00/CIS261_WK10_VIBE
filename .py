# John Barnett
# CIS261
# WK10 VIBE CODING

import os
import sys
import termios
import tty

FILE_NAME = "student_grades.txt"


def calculate_average(test1, test2, test3):
    """Return the average of three test scores."""
    return (test1 + test2 + test3) / 3


def calculate_grade(average):
    """Return the letter grade for a numeric average."""
    if average >= 90:
        return "A"
    if average >= 80:
        return "B"
    if average >= 70:
        return "C"
    if average >= 60:
        return "D"
    return "F"


def load_students(filename):
    """Load student records from a pipe-delimited file."""
    students = []

    if not os.path.exists(filename):
        print(f"No saved records found at {filename}.")
        return students

    try:
        with open(filename, "r", encoding="utf-8") as file:
            for line_number, line in enumerate(file, start=1):
                line = line.strip()
                if not line:
                    continue

                parts = line.split("|")
                if len(parts) != 7:
                    print(f"Skipping invalid record on line {line_number}.")
                    continue

                name, student_id, test1, test2, test3, average, grade = parts

                students.append({
                    "name": name,
                    "id": student_id,
                    "test1": float(test1),
                    "test2": float(test2),
                    "test3": float(test3),
                    "average": float(average),
                    "grade": grade,
                })

        print(f"Loaded {len(students)} student record(s) from {filename}.")
    except OSError as error:
        print(f"Error reading file: {error}")

    return students


def save_students(filename, students):
    """Save all student records to a pipe-delimited file."""
    try:
        with open(filename, "w", encoding="utf-8") as file:
            for student in students:
                file.write(
                    f"{student['name']}|{student['id']}|{student['test1']:.2f}|"
                    f"{student['test2']:.2f}|{student['test3']:.2f}|"
                    f"{student['average']:.2f}|{student['grade']}\n"
                )
        print(f"Records saved successfully to {filename}.")
    except OSError as error:
        print(f"Error saving file: {error}")


def add_student(students):
    """Prompt for a student record and append it to the list."""
    try:
        name = input("Enter student name: ").strip()
        student_id = input("Enter student ID: ").strip()
        test1 = float(input("Enter Test 1 score: "))
        test2 = float(input("Enter Test 2 score: "))
        test3 = float(input("Enter Test 3 score: "))

        average = calculate_average(test1, test2, test3)
        grade = calculate_grade(average)

        students.append({
            "name": name,
            "id": student_id,
            "test1": test1,
            "test2": test2,
            "test3": test3,
            "average": average,
            "grade": grade,
        })

        save_students(FILE_NAME, students)
        print("Student added successfully.\n")
    except ValueError:
        print("Invalid score entered. Please enter numeric values only.\n")


def display_students(students):
    """Display all student records in a formatted table."""
    if not students:
        print("No student records available.")
        return

    print("\nStudent Records")
    print("=" * 110)
    print(f"{'Name':<15} {'ID':<10} {'Test 1':>8} {'Test 2':>8} {'Test 3':>8} {'Average':>10} {'Grade':>6}")
    print("-" * 110)

    for student in students:
        print(
            f"{student['name']:<15} {student['id']:<10} "
            f"{student['test1']:>8.2f} {student['test2']:>8.2f} "
            f"{student['test3']:>8.2f} {student['average']:>10.2f} "
            f"{student['grade']:>6}"
        )

    print("=" * 110)


def display_statistics(students):
    """Display highest, lowest, and class average."""
    if not students:
        print("No records available to calculate statistics.")
        return

    averages = [student["average"] for student in students]
    highest = max(averages)
    lowest = min(averages)
    class_average = sum(averages) / len(averages)

    print("\nClass Statistics")
    print("=" * 40)
    print(f"Highest Average: {highest:.2f}")
    print(f"Lowest Average:  {lowest:.2f}")
    print(f"Class Average:   {class_average:.2f}")
    print("=" * 40)


def search_student(students):
    """Search for a student by name in a case-insensitive way."""
    if not students:
        print("No student records available to search.")
        return

    query = input("Enter student name to search: ").strip().lower()
    matches = [student for student in students if query in student["name"].lower()]

    if not matches:
        print("No matching student found.")
        return

    print("\nMatching Students")
    print("=" * 110)
    for student in matches:
        print(
            f"{student['name']:<15} {student['id']:<10} "
            f"{student['test1']:>8.2f} {student['test2']:>8.2f} "
            f"{student['test3']:>8.2f} {student['average']:>10.2f} "
            f"{student['grade']:>6}"
        )
    print("=" * 110)


def get_menu_choice():
    """Read a menu choice, allowing the user to press ESC to exit."""
    try:
        fd = sys.stdin.fileno()
        old_settings = termios.tcgetattr(fd)
        try:
            tty.setcbreak(fd)
            key = sys.stdin.read(1)
        finally:
            termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)

        if key == "\x1b":
            return "ESC"
        return key
    except Exception:
        return input("Enter choice (1-5, or ESC to exit): ").strip().lower()


def show_menu():
    """Display the program menu."""
    print("\nStudent Grade Calculator")
    print("1. Add student")
    print("2. Display all students")
    print("3. Search student")
    print("4. Class statistics")
    print("5. Save records")
    print("6. Exit (ESC)")


def main():
    students = load_students(FILE_NAME)
    print("Type ESC at the menu to exit the program.\n")

    while True:
        show_menu()
        choice = get_menu_choice()

        if choice in ("6", "esc", "ESC"):
            print("\nExiting program. Saving records...")
            save_students(FILE_NAME, students)
            break

        if choice == "1":
            add_student(students)
        elif choice == "2":
            display_students(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            display_statistics(students)
        elif choice == "5":
            save_students(FILE_NAME, students)
        else:
            print("Invalid choice. Please enter 1-6 or ESC.\n")


if __name__ == "__main__":
    main()

