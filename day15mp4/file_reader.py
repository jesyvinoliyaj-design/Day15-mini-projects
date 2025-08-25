import logging
import os

# Setup logging
logging.basicConfig(
    filename="file_errors.log",
    level=logging.ERROR,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def read_file(filename):
    file = None
    try:
        # Outer try for file opening
        try:
            if not os.path.exists(filename):
                raise FileNotFoundError(f"{filename} does not exist")

            file = open(filename, "r")

            if not file.readable():
                raise PermissionError(f"No read permission for {filename}")

        except (FileNotFoundError, PermissionError) as e:
            logging.error(str(e))
            print(f"❌ Error: {e}")
            return

        # Inner try for reading content
        try:
            print(f"\n📖 Contents of {filename}:")
            print("-" * 40)
            for line in file:
                print(line.strip())

        except Exception as e:
            logging.error(f"Error reading {filename}: {str(e)}")
            print(f"❌ Reading error: {e}")

    finally:
        if file:
            file.close()
            print(f"\n🔒 File {filename} closed safely.")

if __name__ == "__main__":
    fname = input("Enter filename to read: ")
    read_file(fname)
