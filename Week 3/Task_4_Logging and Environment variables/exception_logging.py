import logging

logging.basicConfig(
    filename="error.log",
    level=logging.ERROR,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

try:
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))

    result = num1 / num2

    print("Result:", result)

except ZeroDivisionError:
    logging.exception("Division by zero attempted")
    print("Cannot divide by zero!")

except ValueError:
    logging.exception("Invalid input entered")
    print("Please enter numbers only!")