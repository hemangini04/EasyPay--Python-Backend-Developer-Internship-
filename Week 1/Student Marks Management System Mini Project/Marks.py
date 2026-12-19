def accept_subject_marks():

    marks = {}

    while True:

        try:
            subjects = int(input("\nEnter number of subjects: "))

            if subjects <= 0:
                raise ValueError("Number of subjects must be greater than zero.")

            break

        except ValueError as e:
            print("Invalid input:", e)

    for i in range(subjects):

        while True:

            subject = input(
                f"\nEnter subject {i + 1}: "
            ).strip()

            if not subject:
                print("Subject name cannot be empty!")
                continue

            if not all(char.isalpha() or char.isspace() for char in subject):
                print("Subject name should contain only alphabets!")
                continue

            if subject in marks:
                print("Subject already entered!")
                continue

            break

        while True:

            try:

                mark = float(
                    input(f"Enter marks for {subject}: ")
                )

                if mark < 0 or mark > 100:
                    raise ValueError("Marks must be between 0 and 100.")

                marks[subject] = mark

                break

            except ValueError as e:

                print("Invalid marks:", e)

    return marks


def calculate_total(marks):

    return sum(marks.values())


def calculate_percentage(marks):

    total = calculate_total(marks)

    maximum_marks = len(marks) * 100

    return (total / maximum_marks) * 100