def accept_student_details():

    print("\n--- Enter Student Details ---")

    # Accept student name
    name = input("Enter student name: ").strip()

    if not name:
        raise ValueError("Student name cannot be empty!")

    if not all(char.isalpha() or char.isspace() for char in name):
        raise ValueError("Student name should contain only alphabets!")

    # Accept roll number
    roll_no = input("Enter roll number: ").strip()

    if not roll_no:
        raise ValueError("Roll number cannot be empty!")

    # Accept course
    course = input("Enter course: ").strip()

    if not course:
        raise ValueError("Course cannot be empty!")

    student = {
        "Name": name,
        "Roll Number": roll_no,
        "Course": course
    }

    return student