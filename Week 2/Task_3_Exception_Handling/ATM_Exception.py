balance = 10000

try:
    print("===== ATM WITHDRAWAL SYSTEM =====")

    print("Available Balance:", balance)

    amount = float(input("Enter withdrawal amount: "))

    if amount <= 0:
        raise ValueError("Withdrawal amount must be greater than zero!")

    if amount > balance:
        raise Exception("Insufficient account balance!")

    balance = balance - amount

except ValueError as e:
    print("Invalid Input:", e)

except Exception as e:
    print("Transaction Failed:", e)

else:
    print("\nWithdrawal Successful!")
    print("Withdrawn Amount:", amount)
    print("Remaining Balance:", balance)

finally:
    print("\nThank you for using our ATM!")