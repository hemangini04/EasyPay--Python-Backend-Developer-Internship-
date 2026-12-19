print("===== DIVISION CALCULATOR =====")

try:
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    result = num1 / num2

except ZeroDivisionError:
    print("Error: Cannot divide a number by zero!")

except ValueError:
    print("Error: Please enter valid numeric values!")

else:
    print("Division Result:", result)

finally:
    print("Calculation completed!")