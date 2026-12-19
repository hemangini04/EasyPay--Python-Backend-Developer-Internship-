print("===== ADD STUDENT RECORD =====")

name = input("Enter student name: ")
roll_no = input("Enter roll number: ")
course = input("Enter course: ")

with open("students.txt", "a") as file:

    file.write("\nStudent Name: " + name + "\n")
    file.write("Roll Number: " + roll_no + "\n")
    file.write("Course: " + course + "\n")
    file.write("--------------------------\n")

print("\nStudent record added successfully!")