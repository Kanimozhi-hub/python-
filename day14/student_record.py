import csv

def add_student():
    """Add a new student record to the CSV file."""
    name = input("Enter student name: ").strip()
    age = input("Enter student age: ").strip()
    grade = input("Enter student grade: ").strip()

    if not name or not age or not grade:
        print("All fields are required!")
        return

    # Open CSV file in append mode
    with open("students.csv", "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([name, age, grade])
    print("Student record added successfully!")


def view_students():
    """Display all student records from the CSV file."""
    try:
        with open("students.csv", "r") as file:
            reader = csv.reader(file)
            students = list(reader)

            if not students:
                print("\nNo records found.")
                return

            print("\n--- Student Records ---")
            print(f"{'Name':<20} {'Age':<10} {'Grade':<10}")
            print("-" * 40)
            for row in students:
                print(f"{row[0]:<20} {row[1]:<10} {row[2]:<10}")
    except FileNotFoundError:
        print("\nNo records found. Please add a student first.")


def search_student():
    """Search for a student by name."""
    try:
        search_name = input("Enter student name to search: ").strip().lower()
        with open("students.csv", "r") as file:
            reader = csv.reader(file)
            found = False
            for row in reader:
                if row and row[0].lower() == search_name:
                    print("\n--- Student Found ---")
                    print(f"Name:  {row[0]}")
                    print(f"Age:   {row[1]}")
                    print(f"Grade: {row[2]}")
                    found = True
                    break

            if not found:
                print("Student not found.")
    except FileNotFoundError:
        print("\nNo records found. Please add a student first.")

while True:
    print("\n===== Student Record Manager =====")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Please try again.")
