def display_result(student, marks, total, percentage, grade):

    print("\n========== STUDENT RESULT ==========")

    for key, value in student.items():
        print(key, ":", value)

    print("\nSubject-wise Marks:")

    for subject, mark in marks.items():
        print(subject, ":", mark)

    print("\nTotal Marks:", total)
    print("Percentage:", round(percentage, 2), "%")
    print("Grade:", grade)

    print("====================================")