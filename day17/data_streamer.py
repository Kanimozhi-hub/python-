import csv

def csv_reader(filename, filter_func=None):
    with open(filename, "r", newline='') as file:
        reader = csv.DictReader(file)
        for row in reader:
            if filter_func is None or filter_func(row):
                yield row

# Filter condition: Salary > 50,000
def high_salary(row):
    return int(row["Salary"]) > 50000

# Create stream
stream = csv_reader("employees.csv", filter_func=high_salary)

# Read and print filtered rows
for record in stream:
    print(record)
