
import employee_operations as emp

while True:

    print("\n===== EMPLOYEE MANAGEMENT SYSTEM =====")

    print("1. Add Employee")
    print("2. Display Employees")
    print("3. Search Employee")
    print("4. Update Employee")
    print("5. Delete Employee")
    print("6. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        emp.add_employee()

    elif choice == "2":
        emp.display_employees()

    elif choice == "3":
        emp.search_employee()

    elif choice == "4":
        emp.update_employee()

    elif choice == "5":
        emp.delete_employee()

    elif choice == "6":
        print("Exiting Employee Management System!")
        break

    else:
        print("Invalid choice. Please try again.")
