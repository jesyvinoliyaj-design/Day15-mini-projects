import logging
import re

# Setup logging
logging.basicConfig(
    filename="logs.txt",
    level=logging.ERROR,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# Custom exception
class PasswordTooWeakError(Exception):
    pass

def validate_registration(name, email, age, password):
    try:
        # Pre-checks with assert
        assert name and email and password, "All fields are required"

        # Name & email validation
        if not isinstance(name, str):
            raise TypeError("Name must be a string")
        if not isinstance(email, str):
            raise TypeError("Email must be a string")
        if "@" not in email:
            raise ValueError("Invalid email format")

        # Age validation
        try:
            age = int(age)
        except ValueError:
            raise ValueError("Age must be an integer")
        if age < 13:
            raise ValueError("Age must be 13 or above")

        # Password validation
        if len(password) < 6 or not re.search(r"[0-9]", password):
            raise PasswordTooWeakError("Password must be at least 6 characters and contain a number")

        print("✅ Registration successful!")
        return {"name": name, "email": email, "age": age, "password": password}

    except (TypeError, ValueError, PasswordTooWeakError, AssertionError) as e:
        logging.error(f"Validation error: {str(e)}")
        print(f"❌ Error: {e}")
        return None
    except Exception as e:
        logging.error(f"Unexpected error: {str(e)}")
        print("❌ Unexpected error occurred.")
        return None

if __name__ == "__main__":
    name = input("Enter name: ")
    email = input("Enter email: ")
    age = input("Enter age: ")
    password = input("Enter password: ")
    validate_registration(name, email, age, password)
