import sys

students = ["Jesy", "Liya", "Vino", "John Kennedy", "Jonathan", "Jeyarani", "Shiny Musmana", "Jeyakumar"]
grades = {}
valid_entries = 0

class InvalidGradeError(Exception):
    """Custom exception for invalid grade entries"""
    pass

def get_grade(student):
    global valid_entries
    try:
        grade = input(f"Enter grade (0-100) for {student}: ")
        grade = int(grade)
        if grade < 0 or grade > 100:
            raise InvalidGradeError(f"Grade for {student} must be between 0 and 100.")
        grades[student] = grade
        valid_entries += 1
    except ValueError:
        print("❌ Invalid input. Please enter a number.")
        return get_grade(student)  # recursion retry
    except InvalidGradeError as e:
        print(f"❌ {e}")
        return get_grade(student)  # recursion retry
    finally:
        print(f"📊 Valid entries so far: {valid_entries}")

def calculate_results():
    print("\n===== Final Results =====")
    for student, grade in grades.items():
        if grade >= 90:
            result = "A"
        elif grade >= 75:
            result = "B"
        elif grade >= 50:
            result = "C"
        else:
            result = "F"
        print(f"{student}: {grade} -> Grade {result}")

if __name__ == "__main__":
    print("🎓 Grade Calculator Started")
    for student in students:
        get_grade(student)
    calculate_results()
    print("\n✅ Program Finished")
