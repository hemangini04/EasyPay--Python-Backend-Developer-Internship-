class Parent:

    def parent_method(self):
        print("This is the parent class")


class Child(Parent):

    def child_method(self):
        print("This is the child class")


obj = Child()

obj.parent_method()
obj.child_method()