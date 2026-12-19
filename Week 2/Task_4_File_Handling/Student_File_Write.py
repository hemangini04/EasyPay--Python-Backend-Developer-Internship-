print("===== STUDENT DETAILS =====")

name = input("Enter student name: ")
roll_no = input("Enter roll number: ")
course = input("Enter course: ")

with open("students.txt", "w") as file:

    file.write("Student Name: " + name + "\n")
    file.write("Roll Number: " + roll_no + "\n")
    file.write("Course: " + course + "\n")

print("\nStudent details saved successfully!")