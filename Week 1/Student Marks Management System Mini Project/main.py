from Student_Details import accept_student_details

from Marks import (
    accept_subject_marks,
    calculate_total,
    calculate_percentage
)

from Grade import calculate_grade

from Result import display_result


def main():

    print("STUDENT MARKS MANAGEMENT SYSTEM")

    student = accept_student_details()

    marks = accept_subject_marks()

    if not marks:
        print("Unable to generate result.")
        return

    total = calculate_total(marks)

    percentage = calculate_percentage(marks)

    grade = calculate_grade(percentage)

    display_result(
        student,
        marks,
        total,
        percentage,
        grade
    )


if __name__ == "__main__":
    main()