import csv
import logging
import os

# ---------- Logging Setup ----------
logging.basicConfig(filename="errors.log",
                    level=logging.ERROR,
                    format="%(asctime)s - %(levelname)s - %(message)s")

# ---------- Custom Exception ----------
class InvalidCSVFormatError(Exception):
    pass

# ---------- CSV Uploader ----------
class CSVUploader:
    def __init__(self, filename):
        self.filename = filename
        self.data = []

    def validate_row(self, row):
        """ Validate row (example: expecting Name, Age, Email) """
        if len(row) != 3:
            raise InvalidCSVFormatError(f"Row length invalid: {row}")

        name, age, email = row

        if not name.isalpha():
            raise ValueError(f"Invalid Name: {name}")

        if not age.isdigit() or int(age) <= 0:
            raise ValueError(f"Invalid Age: {age}")

        if "@" not in email or "." not in email:
            raise ValueError(f"Invalid Email: {email}")

        return {"name": name, "age": int(age), "email": email}

    def upload(self):
        try:
            if not os.path.exists(self.filename):
                raise FileNotFoundError(f"File {self.filename} not found")

            with open(self.filename, newline='', encoding="utf-8") as csvfile:
                reader = csv.reader(csvfile)

                try:
                    header = next(reader)
                    if header != ["Name", "Age", "Email"]:
                        raise InvalidCSVFormatError("CSV header must be: Name, Age, Email")

                    for row in reader:
                        try:
                            validated = self.validate_row(row)
                            self.data.append(validated)
                        except Exception as e:
                            logging.error(f"Row error: {row} -> {e}")
                            print(f"⚠ Skipping invalid row: {row}")

                except StopIteration:
                    raise InvalidCSVFormatError("CSV file is empty")

        except FileNotFoundError as e:
            logging.error(str(e))
            print("❌", e)

        except InvalidCSVFormatError as e:
            logging.error(str(e))
            print("❌ Invalid CSV format:", e)

        except Exception as e:
            logging.error(str(e))
            print("❌ Unexpected error:", e)

        else:
            print("✅ File uploaded successfully. Valid rows:")
            for row in self.data:
                print(row)

        finally:
            print("📂 Upload process completed.")

# ---------- Main ----------
if __name__ == "__main__":
    uploader = CSVUploader("sample.csv")
    uploader.upload()
