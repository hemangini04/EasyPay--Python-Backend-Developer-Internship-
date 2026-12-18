class Calculator:

    def calculate(self, a, b):
        pass


class Addition(Calculator):

    def calculate(self, a, b):
        return a + b


class Subtraction(Calculator):

    def calculate(self, a, b):
        return a - b


class Multiplication(Calculator):

    def calculate(self, a, b):
        return a * b


add = Addition()
sub = Subtraction()
mul = Multiplication()

print("Addition:", add.calculate(10, 5))
print("Subtraction:", sub.calculate(10, 5))
print("Multiplication:", mul.calculate(10, 5))