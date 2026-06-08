# ==========================================
# BMI MANAGEMENT SYSTEM PROJECT
# ==========================================

import csv
from datetime import datetime

# BMI Calculate Function
def calculate_bmi(weight, height):
    bmi = weight / (height ** 2)
    return round(bmi, 2)

# BMI Category Function
def bmi_category(bmi):
    if bmi < 18.5:
        return "Underweight"
    elif bmi < 25:
        return "Normal Weight"
    elif bmi < 30:
        return "Overweight"
    else:
        return "Obese"

# Save Data Function
def save_data(name, age, gender, weight, height, bmi, category):
    with open("bmi_records.csv", "a", newline="") as file:
        writer = csv.writer(file)

        writer.writerow([
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            name,
            age,
            gender,
            weight,
            height,
            bmi,
            category
        ])

# Display Records
def display_records():
    try:
        with open("bmi_records.csv", "r") as file:
            print("\n========== BMI RECORDS ==========\n")
            print(file.read())
    except FileNotFoundError:
        print("No records found!")

# Statistics Function
def bmi_statistics():
    try:
        bmi_values = []

        with open("bmi_records.csv", "r") as file:
            reader = csv.reader(file)

            for row in reader:
                bmi_values.append(float(row[6]))

        if len(bmi_values) > 0:
            avg_bmi = sum(bmi_values) / len(bmi_values)

            print("\n===== BMI STATISTICS =====")
            print("Total Records :", len(bmi_values))
            print("Average BMI   :", round(avg_bmi, 2))
            print("Maximum BMI   :", max(bmi_values))
            print("Minimum BMI   :", min(bmi_values))
        else:
            print("No data available.")

    except:
        print("No records available!")

# Main Menu
while True:

    print("\n")
    print("=" * 40)
    print("      BMI MANAGEMENT SYSTEM")
    print("=" * 40)

    print("1. Calculate BMI")
    print("2. View Records")
    print("3. BMI Statistics")
    print("4. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":

        print("\nEnter User Details")

        name = input("Name: ")
        age = int(input("Age: "))
        gender = input("Gender (Male/Female): ")

        weight = float(input("Weight (kg): "))
        height_cm = float(input("Height (cm): "))

        height_m = height_cm / 100

        bmi = calculate_bmi(weight, height_m)

        category = bmi_category(bmi)

        print("\n===== RESULT =====")
        print("Name     :", name)
        print("Age      :", age)
        print("Gender   :", gender)
        print("Weight   :", weight, "kg")
        print("Height   :", height_cm, "cm")
        print("BMI      :", bmi)
        print("Category :", category)

        save_data(
            name,
            age,
            gender,
            weight,
            height_cm,
            bmi,
            category
        )

        print("\nRecord Saved Successfully!")

    elif choice == "2":
        display_records()

    elif choice == "3":
        bmi_statistics()

    elif choice == "4":
        print("Thank You For Using BMI System")
        break

    else:
        print("Invalid Choice! Try Again.")