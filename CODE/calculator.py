class Calculator:

    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        return a / b

    def power(self, a, b):
        return a ** b


calculator = Calculator()

while True:

    print("\n===== PYTHON CALCULATOR =====")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exponentiation")
    print("6. Exit")

    try:
        choice = int(input("Choose an operation: "))

        if choice == 6:
            print("Calculator closed.")
            break

        if choice not in range(1, 6):
            print("Invalid choice. Try again.")
            continue

        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))

        if choice == 1:
            result = calculator.add(num1, num2)

        elif choice == 2:
            result = calculator.subtract(num1, num2)

        elif choice == 3:
            result = calculator.multiply(num1, num2)

        elif choice == 4:
            result = calculator.divide(num1, num2)

        elif choice == 5:
            result = calculator.power(num1, num2)

        print("Result:", result)

    except ValueError:
        print("Error: Please enter valid numbers.")

    except ZeroDivisionError:
        print("Error: Cannot divide by zero.")

    except OverflowError:
        print("Error: Result is too large.")