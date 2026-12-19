import Marks as marks
def display_result(student):

    print("\n========== STUDENT RESULT ==========")

    print("Name:", student["Name"])
    print("Roll Number:", student["Roll Number"])
    print("Course:", student["Course"])

    print("\nSubject-wise Marks:")

    for subject, mark in student["Marks"].items():
        print(subject, ":", mark)

    print("\nTotal Marks:", student["Total"])
    print("Percentage:", round(student["Percentage"], 2), "%")
    print("Grade:", student["Grade"])

    print("====================================")


def display_all_students(students):

    if not students:
        print("\nNo student records available!")
        return

    print("\n========== ALL STUDENT RECORDS ==========")

    for roll_no, student in students.items():
        display_result(student)

    print("\nTotal Students:", len(students))


def search_student(students):

    if not students:
        print("\nNo student records available!")
        return

    roll_no = input("\nEnter student roll number to search: ").strip()

    if roll_no in students:

        print("\nStudent Found Successfully!")

        display_result(students[roll_no])

    else:

        print("\nStudent with roll number", roll_no, "does not exist!")