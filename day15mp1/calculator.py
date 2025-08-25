import logging
from datetime import datetime

# Setup logging
logging.basicConfig(
    filename="logs.txt",
    level=logging.ERROR,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# Custom Exception
class InvalidOperationError(Exception):
    pass

def calculate(a, b, operator):
    try:
        if operator == '+':
            return a + b
        elif operator == '-':
            return a - b
        elif operator == '*':
            return a * b
        elif operator == '/':
            return a / b   # ZeroDivisionError handled below
        elif operator == '%':
            return a % b
        else:
            raise InvalidOperationError(f"Invalid operator: {operator}")
    except ZeroDivisionError as e:
        logging.error("Attempted division by zero")
        print("Error: Cannot divide by zero!")
    except InvalidOperationError as e:
        logging.error(str(e))
        print(f"Error: {e}")
    except Exception as e:
        logging.error(f"Unexpected error: {str(e)}")
        print("Something went wrong.")
    else:
        print("Calculation successful!")
    finally:
        print("Calculation attempt finished.")

if __name__ == "__main__":
    try:
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))
        op = input("Enter operator (+, -, *, /, %): ")
        result = calculate(a, b, op)
        if result is not None:
            print(f"Result: {result}")
    except ValueError:
        logging.error("Non-numeric input provided")
        print("Error: Please enter valid numbers.")
