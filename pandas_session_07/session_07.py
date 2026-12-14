
import pandas as pd

# ==========================================
# 1. Creating New Columns
# ==========================================

data = {
    "Name": ["Ali", "Sara", "Ahmed", "Usman"],
    "Math": [80, 90, 75, 85],
    "English": [70, 85, 80, 90]
}

df = pd.DataFrame(data)

df["Total"] = df["Math"] + df["English"]
df["Average"] = df["Total"] / 2
df["Department"] = "Computer Science"

df["Result"] = df["Average"].apply(
    lambda x: "Pass" if x >= 80 else "Fail"
)

print("\n1. Creating New Columns")
print(df)


# ==========================================
# 2. Updating Existing Data
# ==========================================

df.loc[0, "Math"] = 95
df["English"] = df["English"] + 5

df.loc[df["Math"] < 80, "Math"] = 80

print("\n2. Updating Data")
print(df)


# ==========================================
# 3. Deleting and Renaming
# ==========================================

student_data = {
    "Student_Name": ["Ali", "Sara", "Ahmed", "Usman"],
    "Math_Marks": [80, 90, 75, 85],
    "English_Marks": [70, 85, 80, 90],
    "Department": ["CS", "IT", "CS", "SE"]
}

students = pd.DataFrame(student_data)

students.rename(
    columns={
        "Student_Name": "Name",
        "Math_Marks": "Math",
        "English_Marks": "English"
    },
    inplace=True
)

students.drop(columns=["Department"], inplace=True)
students.drop(index=2, inplace=True)

print("\n3. Deleting and Renaming")
print(students)


# ==========================================
# 4. Applying Functions and Lambda
# ==========================================

marks_data = {
    "Name": ["Ali", "Sara", "Ahmed", "Usman"],
    "Math": [80, 90, 75, 85]
}

marks_df = pd.DataFrame(marks_data)


def calculate_percentage(marks):
    return (marks / 100) * 100


marks_df["Percentage"] = marks_df["Math"].apply(
    calculate_percentage
)

marks_df["Double_Math"] = marks_df["Math"].apply(
    lambda x: x * 2
)

print("\n4. Applying Functions")
print(marks_df)
