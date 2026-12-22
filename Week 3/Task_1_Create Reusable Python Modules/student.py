
def add_student():

    # Validate student name
    while True:
        try:
            name = input("Enter student name: ")

            if not name.strip():
                raise ValueError("Student name cannot be empty!")

            if not name.replace(" ", "").isalpha():
                raise ValueError("Student name must contain only letters!")

            break

        except ValueError as e:
            print("Invalid Input:", e)
            print("Please enter a valid name.\n")

    # Validate roll number
    roll_no = input("Enter roll number: ")

    marks = []

    # Validate number of subjects
    while True:
        try:
            subjects = int(input("Enter number of subjects: "))

            if subjects <= 0:
                raise ValueError("Number of subjects must be greater than zero!")

            break

        except ValueError:
            print("Please enter a valid positive number.")

    # Validate marks
    for i in range(subjects):

        while True:
            try:
                mark = float(input(f"Enter marks for subject {i + 1}: "))

                if mark < 0 or mark > 100:
                    raise ValueError("Marks must be between 0 and 100!")

                marks.append(mark)
                break

            except ValueError as e:
                print("Invalid Input:", e)

    student = {
        "name": name,
        "roll_no": roll_no,
        "marks": marks
    }

    return student


def calculate_percentage(marks):

    if not marks:
        return 0

    return sum(marks) / len(marks)


def display_student(student):

    print("\n----- Student Details -----")

    print("Name:", student["name"])
    print("Roll Number:", student["roll_no"])
    print("Marks:", student["marks"])

    percentage = calculate_percentage(student["marks"])

    print("Percentage:", percentage, "%")

    if percentage >= 40:
        print("Result: Pass")
    else:
        print("Result: Fail")
