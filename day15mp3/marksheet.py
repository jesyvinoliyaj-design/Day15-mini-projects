import logging

# Setup logging
logging.basicConfig(
    filename="marksheet_errors.log",
    level=logging.ERROR,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# Custom exception
class InvalidMarkError(Exception):
    pass

def calculate_grade(marks):
    avg = sum(marks) / len(marks)
    if avg >= 90:
        return "A+"
    elif avg >= 75:
        return "A"
    elif avg >= 60:
        return "B"
    elif avg >= 50:
        return "C"
    else:
        return "F"

def process_student(name, subjects):
    try:
        marks = []
        for subject, score in subjects.items():
            # Check for invalid marks
            if score < 0:
                raise ValueError(f"Negative mark in {subject}")
            if score > 100:
                raise InvalidMarkError(f"Invalid mark (>100) in {subject}")
            marks.append(score)

        total = sum(marks)
        grade = calculate_grade(marks)

    except (ValueError, InvalidMarkError) as e:
        logging.error(f"Student {name} skipped: {str(e)}")
        print(f"❌ Skipping {name}: {e}")
        return None

    else:
        print(f"\n✅ Marksheet for {name}")
        print("-" * 30)
        for subject, score in subjects.items():
            print(f"{subject}: {score}")
        print(f"Total: {total}")
        print(f"Grade: {grade}")
        return {"name": name, "total": total, "grade": grade}

    finally:
        print(f"Finished processing {name}\n")

if __name__ == "__main__":
    students = [
        {"name": "Jesy", "subjects": {"Math": 95, "Science": 89, "English": 92}},
        {"name": "Vino", "subjects": {"Math": 45, "Science": -10, "English": 60}},
        {"name": "Liya", "subjects": {"Math": 110, "Science": 78, "English": 88}},
    ]

    results = []
    for student in students:
        result = process_student(student["name"], student["subjects"])
        if result:
            results.append(result)

    print("\n🎓 Final Results:")
    for r in results:
        print(r)

