class Student:

    def display(self, name, roll_no, course):
        self.name = name
        self.roll_no = roll_no
        self.course = course

    def show_details(self):
        print("Name:", self.name)
        print("Roll Number:", self.roll_no)
        print("Course:", self.course)


s1 = Student()

s1.display("Hemangini", 101, "MCA")

s1.show_details()