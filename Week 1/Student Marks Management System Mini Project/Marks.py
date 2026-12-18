def accept_subject_marks():

    marks = {}

    subjects = int(input("Enter number of subjects: "))

    for i in range(subjects):

        subject = input(f"Enter subject {i + 1}: ")

        mark = float(input(f"Enter marks for {subject}: "))

        if mark < 0 or mark > 100:
            print("Invalid marks!")
            return None

        marks[subject] = mark

    return marks


def calculate_total(marks):

    return sum(marks.values())


def calculate_percentage(marks):

    total = calculate_total(marks)

    maximum_marks = len(marks) * 100

    return (total / maximum_marks) * 100