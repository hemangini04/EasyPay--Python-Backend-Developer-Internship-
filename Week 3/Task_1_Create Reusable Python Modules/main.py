
import student
import calculator

while True:

    print("\n===== MAIN MENU =====")
    print("1. Add Student")
    print("2. Calculator")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":

        student_data = student.add_student()
        student.display_student(student_data)

    elif choice == "2":

        print("\n--- Calculator ---")

        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))

        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")

        operation = input("Select operation: ")

        if operation == "1":
            print("Result:", calculator.add(a, b))

        elif operation == "2":
            print("Result:", calculator.subtract(a, b))

        elif operation == "3":
            print("Result:", calculator.multiply(a, b))

        elif operation == "4":
            print("Result:", calculator.divide(a, b))

        else:
            print("Invalid operation")

    elif choice == "3":
        print("Thank you for using the program!")
        break

    else:
        print("Invalid choice. Try again.")
