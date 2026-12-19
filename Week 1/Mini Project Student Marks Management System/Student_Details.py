def accept_student_details():

    print("\n--- Enter Student Details ---")

    name = input("Enter student name: ").strip()

    if not name:
        raise ValueError("Student name cannot be empty!")

    roll_no = input("Enter roll number: ").strip()

    if not roll_no:
        raise ValueError("Roll number cannot be empty!")

    course = input("Enter course: ").strip()

    if not course:
        raise ValueError("Course cannot be empty!")

    student = {
        "Name": name,
        "Roll Number": roll_no,
        "Course": course
    }

    return student