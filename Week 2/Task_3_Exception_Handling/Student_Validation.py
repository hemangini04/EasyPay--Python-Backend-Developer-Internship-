print("===== STUDENT MARKS VALIDATION =====")

try:
    name = input("Enter student name: ").strip()

    if not name:
        raise ValueError("Student name cannot be empty!")

    if not all(char.isalpha() or char.isspace() for char in name):
        raise ValueError("Student name should contain only alphabets!")

    roll_no = input("Enter roll number: ").strip()

    if not roll_no:
        raise ValueError("Roll number cannot be empty!")

    marks = float(input("Enter student marks: "))

    if marks < 0 or marks > 100:
        raise ValueError("Marks must be between 0 and 100!")

except ValueError as e:
    print("Validation Error:", e)

else:
    print("\nStudent Details:")
    print("Name:", name)
    print("Roll Number:", roll_no)
    print("Marks:", marks)
    print("Student details validated successfully!")

finally:
    print("\nStudent validation completed.")