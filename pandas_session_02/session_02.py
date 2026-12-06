import pandas as pd


# ==================================================
# Exercise 1: Load and Select Data from a CSV File
# ==================================================

sales = pd.read_csv(
    "pandas_session_02/sales.csv",
    usecols=["Product", "Price"],
    nrows=5
)

print("Selected Sales Data:")
print(sales)


# ==================================================
# Exercise 2: Create a DataFrame from a Dictionary
# ==================================================

sample_data = {
    "Student_ID": [1, 2, 3, 4, 5],
    "Name": ["Ali", "Sara", "Bilal", "Zainab", "Usman"],
    "Subject": [
        "Python",
        "Data Science",
        "Python",
        "Statistics",
        "Data Science"
    ],
    "Marks": [78, 56, 77, 88, 58],
    "Passed": [True, True, True, True, True]
}

students = pd.DataFrame(sample_data)

print("\nStudent Data:")
print(students)


# ==================================================
# Exercise 3: Save DataFrame in Different Formats
# ==================================================

students.to_csv("students_data.csv", index=False)

students.to_excel("students_data.xlsx", index=False)


# ==================================================
# Exercise 4: Load Data from an Excel File
# ==================================================

loaded_students = pd.read_excel("students_data.xlsx")

print("\nLoaded Student Data from Excel:")
print(loaded_students)