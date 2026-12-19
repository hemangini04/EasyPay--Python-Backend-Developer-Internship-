print("===== STUDENT RECORDS =====")

try:

    with open("students.txt", "r") as file:

        content = file.read()

        print(content)

except FileNotFoundError:

    print("Error: Student records file not found!")