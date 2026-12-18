class Employee:

    def display(self, emp_id, name, salary):
        self.emp_id = emp_id
        self.name = name
        self.salary = salary

    def show_details(self):
        print("Employee ID:", self.emp_id)
        print("Name:", self.name)
        print("Salary:", self.salary)


e1 = Employee()
e2 = Employee()

e1.display(101, "Rahul", 25000)
e2.display(102, "Priya", 30000)

e1.show_details()

print("----------------")

e2.show_details()