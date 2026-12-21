import csv
import json
import requests

# Step 1: Create students.csv
with open("students.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow(["roll_no", "name", "subject1",
                     "subject2", "subject3"])

    writer.writerow([1, "Aarav Sharma", 85, 90, 78])
    writer.writerow([2, "Priya Nair", 72, 88, 91])
    writer.writerow([3, "Rahul Verma", 55, 63, 70])
    writer.writerow([4, "Sneha Iyer", 92, 95, 89])
    writer.writerow([5, "Karan Mehta", 40, 49, 58])


# Step 2: Create supplementary JSON
extra_data = [
    {"roll_no": 1, "email": "aarav.sharma@example.com", "city": "Hyderabad"},
    {"roll_no": 2, "email": "priya.nair@example.com", "city": "Bengaluru"},
    {"roll_no": 3, "email": "rahul.verma@example.com", "city": "Chennai"},
    {"roll_no": 4, "email": "sneha.iyer@example.com", "city": "Pune"},
    {"roll_no": 5, "email": "karan.mehta@example.com", "city": "Delhi"}
]

with open("supplementary.json", "w") as file:
    json.dump(extra_data, file, indent=4)


# Step 3: Calculate grade
def calculate_grade(percentage):

    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    else:
        return "D"


# Step 4: Read CSV and calculate totals
def read_students():

    students = []

    with open("students.csv", "r") as file:
        reader = csv.DictReader(file)

        for row in reader:

            marks = [
                int(row["subject1"]),
                int(row["subject2"]),
                int(row["subject3"])
            ]

            total = sum(marks)
            percentage = total / 300 * 100

            student = {
                "roll_no": int(row["roll_no"]),
                "name": row["name"],
                "marks": marks,
                "total": total,
                "percentage": round(percentage, 2),
                "grade": calculate_grade(percentage)
            }

            students.append(student)

    return students


# Step 5: Read supplementary JSON data
def fetch_data():

    with open("supplementary.json", "r") as file:
        data = json.load(file)

    return data


# Step 6: Combine student information
def combine_data(students, extra_data):

    for student in students:

        for extra in extra_data:

            if student["roll_no"] == extra["roll_no"]:

                student["email"] = extra["email"]
                student["city"] = extra["city"]

    return students


# Step 7: Main function
def main():

    students = read_students()

    extra_data = fetch_data()

    results = combine_data(students, extra_data)

    with open("combined_result.json", "w") as file:
        json.dump(results, file, indent=4)

    print("Combined student results saved successfully!")

    for student in results:
        print(student)


# Execute program
if _name_ == "_main_":
    main()