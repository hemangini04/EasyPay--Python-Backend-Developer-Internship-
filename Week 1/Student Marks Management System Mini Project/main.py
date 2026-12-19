from Student_Details import accept_student_details

from Marks import (
    accept_subject_marks,
    calculate_total,
    calculate_percentage
)

from Grade import calculate_grade

from Result import display_all_students, search_student

from custom_exceptions import StudentAlreadyExistsError


# Dictionary to store all student records
students = {}


def add_student():

    try:

        student = accept_student_details()

        roll_no = student["Roll Number"]

        # Check for duplicate roll number
        if roll_no in students:
            raise StudentAlreadyExistsError(
                "Student details already exist!"
            )

        # Accept marks
        marks = accept_subject_marks()

        # Calculate result
        total = calculate_total(marks)

        percentage = calculate_percentage(marks)

        grade = calculate_grade(percentage)

        # Store complete student record
        student["Marks"] = marks
        student["Total"] = total
        student["Percentage"] = percentage
        student["Grade"] = grade

        students[roll_no] = student

        print("\nStudent record added successfully!")

    except StudentAlreadyExistsError as e:

        print("\nDuplicate Error:", e)

    except ValueError as e:

        print("\nInput Error:", e)


def main():

    while True:

        print("\n========== STUDENT MANAGEMENT SYSTEM ==========")

        print("1. Add Student")
        print("2. Display All Students")
        print("3. Search Student by Roll Number")
        print("4. Exit")

        try:

            choice = int(input("\nEnter your choice: "))

            if choice == 1:

                add_student()

            elif choice == 2:

                display_all_students(students)

            elif choice == 3:

                search_student(students)

            elif choice == 4:

                print("\nExiting Student Management System...")
                break

            else:

                print("\nInvalid choice! Please select 1, 2, 3 or 4.")

        except ValueError:

            print("\nPlease enter a valid numeric choice!")

if __name__ == "__main__":
    main()