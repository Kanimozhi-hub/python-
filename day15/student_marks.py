
class MarksOutOfRangeError(Exception):
    def __init__(self, marks):
        super().__init__(f"Invalid marks: {marks}. Marks should be between 0 and 100.")

def calculate_grade(marks):
    if marks < 0 or marks > 100:
        raise MarksOutOfRangeError(marks)

    if marks >= 90:
        return "A"
    elif marks >= 75:
        return "B"
    elif marks >= 60:
        return "C"
    elif marks >= 40:
        return "D"
    else:
        return "F"

def main():
    print("===== STUDENT MARKS GRADING SYSTEM =====")

    try:
        name = input("Enter student name: ").strip()
        if not name:
            raise ValueError("Name cannot be empty!")

        marks_input = input("Enter marks (0-100): ")
        marks = float(marks_input)  # Can raise ValueError

        grade = calculate_grade(marks)
        print(f"\n Student: {name}")
        print(f" Marks: {marks}")
        print(f" Grade: {grade}")

    except ValueError as e:
        print(" Invalid input:", e)
    except MarksOutOfRangeError as e:
        print("", e)
    finally:
        print("\nThank you for using the Grading System!")

# Run the program
if __name__ == "__main__":
    main()
