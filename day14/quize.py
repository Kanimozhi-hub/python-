import csv

def add_score():
    """Add a new quiz score to the CSV file."""
    name = input("Enter student name: ").strip()
    subject = input("Enter subject: ").strip()
    score = input("Enter score: ").strip()

    if not name or not subject or not score:
        print("All fields are required!")
        return

    # Append data to CSV file
    with open("scores.csv", "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([name, subject, score])
    print("Score added successfully!")


def view_scores():
    """Display all stored quiz scores."""
    try:
        with open("scores.csv", "r") as file:
            reader = csv.reader(file)
            scores = list(reader)

            if not scores:
                print("\nNo scores available.")
                return

            print("\n------ All Quiz Scores ------")
            print(f"{'Name':<20} {'Subject':<15} {'Score':<10}")
            print("-" * 45)
            for row in scores:
                print(f"{row[0]:<20} {row[1]:<15} {row[2]:<10}")
    except FileNotFoundError:
        print("\nNo records found. Please add some scores first.")


def search_score():
    """Search for a student's scores by name."""
    search_name = input("Enter student name to search: ").strip().lower()

    try:
        with open("scores.csv", "r") as file:
            reader = csv.reader(file)
            found = False
            print(f"\nResults for '{search_name.title()}':")
            for row in reader:
                if row and row[0].lower() == search_name:
                    print(f"Subject: {row[1]} | Score: {row[2]}")
                    found = True

            if not found:
                print("No records found for this student.")
    except FileNotFoundError:
        print("\nNo records found. Please add some scores first.")


# ---------- Main Program Loop ----------

while True:
    print("\n===== Quiz Score Manager =====")
    print("1. Add Score")
    print("2. View All Scores")
    print("3. Search Student's Score")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_score()
    elif choice == "2":
        view_scores()
    elif choice == "3":
        search_score()
    elif choice == "4":
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Please try again.")
