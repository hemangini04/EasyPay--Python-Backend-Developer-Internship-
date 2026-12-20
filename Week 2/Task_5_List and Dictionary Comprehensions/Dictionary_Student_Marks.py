names = ["Hemangini", "Priya", "Neha"]
marks = [85, 90, 78]

student_marks = {
    names[i]: marks[i]
    for i in range(len(names))
}

print("Student Marks:", student_marks)