
import json
import os

FILE_NAME = "employee.json"


def load_employees():

    if not os.path.exists(FILE_NAME):
        return []

    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)

    except json.JSONDecodeError:
        print("Invalid JSON file.")
        return []


def save_employees(employees):

    with open(FILE_NAME, "w") as file:
        json.dump(employees, file, indent=4)


def add_employee():

    employees = load_employees()

    emp_id = input("Enter Employee ID: ")

    for employee in employees:
        if employee["id"] == emp_id:
            print("Employee ID already exists!")
            return

    name = input("Enter Employee Name: ")
    department = input("Enter Department: ")
    salary = float(input("Enter Salary: "))

    employee = {
        "id": emp_id,
        "name": name,
        "department": department,
        "salary": salary
    }

    employees.append(employee)

    save_employees(employees)

    print("Employee added successfully!")


def display_employees():

    employees = load_employees()

    if not employees:
        print("No employee records found.")
        return

    print("\n----- Employee Records -----")

    for employee in employees:

        print("\nEmployee ID:", employee["id"])
        print("Name:", employee["name"])
        print("Department:", employee["department"])
        print("Salary:", employee["salary"])


def search_employee():

    employees = load_employees()

    emp_id = input("Enter Employee ID to search: ")

    for employee in employees:

        if employee["id"] == emp_id:

            print("\nEmployee Found!")
            print("ID:", employee["id"])
            print("Name:", employee["name"])
            print("Department:", employee["department"])
            print("Salary:", employee["salary"])

            return

    print("Employee not found!")


def update_employee():

    employees = load_employees()

    emp_id = input("Enter Employee ID to update: ")

    for employee in employees:

        if employee["id"] == emp_id:

            print("1. Update Name")
            print("2. Update Department")
            print("3. Update Salary")

            choice = input("Enter your choice: ")

            if choice == "1":
                employee["name"] = input("Enter new name: ")

            elif choice == "2":
                employee["department"] = input("Enter new department: ")

            elif choice == "3":
                employee["salary"] = float(
                    input("Enter new salary: ")
                )

            else:
                print("Invalid choice!")
                return

            save_employees(employees)

            print("Employee updated successfully!")
            return

    print("Employee not found!")


def delete_employee():

    employees = load_employees()

    emp_id = input("Enter Employee ID to delete: ")

    for employee in employees:

        if employee["id"] == emp_id:

            employees.remove(employee)

            save_employees(employees)

            print("Employee deleted successfully!")
            return

    print("Employee not found!")
