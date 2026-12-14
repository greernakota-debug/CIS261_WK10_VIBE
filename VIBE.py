# Nakota Greer
# CIS261
# WK10 VIBE Coding
"""Student Grade Calculator

Manage student test scores, calculate grades, and save records between runs.
"""

FILE_NAME = "student_grades.txt"
FILE_HEADER = "name|id|test1|test2|test3|average|grade"


class ExitRequested(Exception):
    """Signal that the user wants to save and exit."""


def get_user_input(prompt):
    """Get input from the user, or signal an exit when they type ESC."""
    answer = input(prompt).strip()
    if answer.upper() == "ESC":
        raise ExitRequested
    return answer


def calculate_average(test1, test2, test3):
    """Calculate and return the average of three test scores."""
    return (test1 + test2 + test3) / 3


def calculate_grade(average):
    """Return a letter grade based on the student's average score."""
    if average >= 90:
        return "A"
    if average >= 80:
        return "B"
    if average >= 70:
        return "C"
    if average >= 60:
        return "D"
    return "F"


def get_test_score(test_number):
    """Ask for one test score and ensure it is between 0 and 100."""
    while True:
        score_text = get_user_input(
            f"Enter Test {test_number} score (0-100, or ESC to save and exit): "
        )
        try:
            score = float(score_text)
        except ValueError:
            print("Please enter a valid number.")
            continue

        if 0 <= score <= 100:
            return score
        print("Scores must be between 0 and 100.")


def add_student(students):
    """Collect a student's information, calculate their grade, and save it."""
    print("\nAdd a Student (type ESC at any prompt to save and exit)")

    while True:
        name = get_user_input("Student name: ")
        if not name:
            print("Name cannot be blank.")
        elif "|" in name:
            print("Name cannot contain the pipe character (|).")
        else:
            break

    while True:
        student_id = get_user_input("Student ID: ")
        if not student_id:
            print("Student ID cannot be blank.")
        elif "|" in student_id:
            print("Student ID cannot contain the pipe character (|).")
        else:
            break

    test1 = get_test_score(1)
    test2 = get_test_score(2)
    test3 = get_test_score(3)
    average = calculate_average(test1, test2, test3)
    grade = calculate_grade(average)

    student = {
        "name": name,
        "id": student_id,
        "test1": test1,
        "test2": test2,
        "test3": test3,
        "average": average,
        "grade": grade,
    }
    students.append(student)
    print(f"Record added. Average: {average:.2f} | Grade: {grade}")


def display_students(students):
    """Display every student record in a formatted table."""
    if not students:
        print("\nThere are no student records to display.")
        return

    print("\nStudent Records")
    print(
        f"{'Name':<22} {'ID':<14} {'Test 1':>8} {'Test 2':>8} "
        f"{'Test 3':>8} {'Average':>9} {'Grade':>7}"
    )
    print("-" * 82)
    for student in students:
        print(
            f"{student['name']:<22.22} {student['id']:<14.14} "
            f"{student['test1']:>8.2f} {student['test2']:>8.2f} "
            f"{student['test3']:>8.2f} {student['average']:>9.2f} "
            f"{student['grade']:>7}"
        )


def display_statistics(students):
    """Display the highest, lowest, and overall class averages."""
    if not students:
        print("\nClass statistics are unavailable because there are no records.")
        return

    highest = max(students, key=lambda student: student["average"])
    lowest = min(students, key=lambda student: student["average"])
    class_average = sum(student["average"] for student in students) / len(students)

    print("\nClass Statistics")
    print(
        f"Highest average: {highest['average']:.2f} "
        f"({highest['name']}, ID: {highest['id']})"
    )
    print(
        f"Lowest average:  {lowest['average']:.2f} "
        f"({lowest['name']}, ID: {lowest['id']})"
    )
    print(f"Class average:   {class_average:.2f}")


def search_students(students):
    """Find and display students whose names contain the search text."""
    search_text = get_user_input(
        "Enter all or part of a name to search (or ESC to save and exit): "
    ).casefold()
    matches = [
        student for student in students
        if search_text in student["name"].casefold()
    ]

    if matches:
        display_students(matches)
    else:
        print("No matching students were found.")


def load_students():
    """Load student records from the data file, skipping invalid rows."""
    students = []
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            for line_number, line in enumerate(file, start=1):
                line = line.rstrip("\n")
                if not line:
                    continue
                if line == FILE_HEADER:
                    continue

                fields = line.split("|")
                if len(fields) != 7:
                    print(f"Skipping invalid record on line {line_number}.")
                    continue

                try:
                    name, student_id = fields[0], fields[1]
                    test1, test2, test3 = map(float, fields[2:5])
                    if not name or not student_id:
                        raise ValueError("Name and ID are required.")
                    if not all(0 <= score <= 100 for score in (test1, test2, test3)):
                        raise ValueError("Test scores must be between 0 and 100.")
                except ValueError:
                    print(f"Skipping invalid record on line {line_number}.")
                    continue

                average = calculate_average(test1, test2, test3)
                students.append({
                    "name": name,
                    "id": student_id,
                    "test1": test1,
                    "test2": test2,
                    "test3": test3,
                    "average": average,
                    "grade": calculate_grade(average),
                })
    except FileNotFoundError:
        print("No saved records found. Starting with an empty student list.")
    except OSError as error:
        print(f"Error loading {FILE_NAME}: {error}")

    return students


def save_students(students):
    """Save all student records to the pipe-delimited data file."""
    try:
        with open(FILE_NAME, "w", encoding="utf-8") as file:
            file.write(FILE_HEADER + "\n")
            for student in students:
                file.write(
                    f"{student['name']}|{student['id']}|"
                    f"{student['test1']:.2f}|{student['test2']:.2f}|"
                    f"{student['test3']:.2f}|{student['average']:.2f}|"
                    f"{student['grade']}\n"
                )
        print(f"Records saved to {FILE_NAME}.")
        return True
    except OSError as error:
        print(f"Error saving {FILE_NAME}: {error}")
        return False


def main():
    """Load records and run the Student Grade Calculator menu."""
    print("Welcome to the Student Grade Calculator!")
    print("At any prompt, type ESC to save your records and exit.")
    students = load_students()

    try:
        while True:
            print(
                "\nMenu\n"
                "1. Add a student\n"
                "2. Display all students\n"
                "3. Display class statistics\n"
                "4. Search students by name\n"
                "5. Save records\n"
                "Type ESC to save and exit"
            )
            choice = get_user_input("Choose an option: ").casefold()

            if choice == "1":
                add_student(students)
            elif choice == "2":
                display_students(students)
            elif choice == "3":
                display_statistics(students)
            elif choice == "4":
                search_students(students)
            elif choice == "5":
                save_students(students)
            else:
                print("Please choose 1, 2, 3, 4, or 5, or type ESC to exit.")
    except ExitRequested:
        print("\nSaving records before exit...")
        save_students(students)
        print("Goodbye!")


if __name__ == "__main__":
    main()