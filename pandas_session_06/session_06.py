# Pandas Session 06
# Topic: Data Cleaning

import pandas as pd


# ==================================================
# 1. DETECTING MISSING VALUES
# ==================================================

data = {
    "Name": ["Ali", "Sara", "Ahmed", "Zainab", "Usman"],
    "Age": [22, 24, None, 21, 23],
    "Salary": [50000, 60000, 45000, None, 55000]
}

df = pd.DataFrame(data)

print("\nOriginal Dataset:")
print(df)

# Display missing-value mask
print("\nMissing Value Mask:")
print(df.isna())

# Count missing values in each column
print("\nMissing Values Per Column:")
print(df.isna().sum())

# Count total missing values
print("\nTotal Missing Values:")
print(df.isna().sum().sum())


# ==================================================
# 2. HANDLING MISSING VALUES
# ==================================================

# Replace missing values with 0
df_filled = df.fillna(0)

print("\nDataset After Filling Missing Values:")
print(df_filled)

# Remove rows containing missing values
df_dropped = df.dropna()

print("\nDataset After Dropping Missing Rows:")
print(df_dropped)

# Original dataset remains unchanged
print("\nOriginal Dataset:")
print(df)

# Example of inplace=True
# This modifies the original DataFrame directly.

df_example = df.copy()
df_example.fillna(0, inplace=True)

print("\nDataset Modified Using inplace=True:")
print(df_example)


# ==================================================
# 3. DETECTING AND REMOVING DUPLICATES
# ==================================================

data = {
    "Customer_ID": [101, 102, 103, 101, 104, 102],
    "Name": ["Ali", "Sara", "Ahmed", "Ali", "Usman", "Sara"],
    "City": ["Lahore", "Karachi", "Islamabad",
             "Lahore", "Multan", "Karachi"]
}

df = pd.DataFrame(data)

print("\nCustomer Dataset:")
print(df)

# Detect duplicate rows
print("\nDuplicate Rows:")
print(df.duplicated())

# Count duplicate rows
print("\nTotal Duplicate Rows:")
print(df.duplicated().sum())

# Remove duplicate rows
df_cleaned = df.drop_duplicates()

print("\nDataset After Removing Duplicates:")
print(df_cleaned)

# Check duplicates using only Customer_ID
print("\nDuplicates Based on Customer_ID:")
print(df.duplicated(subset=["Customer_ID"]))


# ==================================================
# 4. DATA TYPES AND CONVERSION
# ==================================================

data = {
    "Name": ["Ali", "Sara", "Ahmed", "Usman"],
    "Age": ["22", "24", "21", "23"],
    "Salary": ["50000", "60000", "45000", "55000"],
    "Experience": ["2", "3", "1", "4"]
}

df = pd.DataFrame(data)

print("\nOriginal Data Types:")
print(df.dtypes)

# Convert Age to integer
df["Age"] = df["Age"].astype(int)

# Convert Salary to float
df["Salary"] = df["Salary"].astype(float)

# Convert Experience to integer
df["Experience"] = df["Experience"].astype(int)

print("\nData Types After Conversion:")
print(df.dtypes)

# Introduce an invalid numerical value
df["Salary"] = ["50000", "60000", "Unknown", "55000"]

print("\nSalary Before Numeric Conversion:")
print(df["Salary"])

# Convert invalid values into NaN
df["Salary"] = pd.to_numeric(
    df["Salary"],
    errors="coerce"
)

print("\nSalary After Numeric Conversion:")
print(df["Salary"])

print("\nSalary Data Type:")
print(df["Salary"].dtype)


# ==================================================
# 5. FINAL DATA CLEANING CHECK
# ==================================================

print("\nFinal Dataset:")
print(df)

print("\nFinal Data Types:")
print(df.dtypes)

print("\nMissing Values:")
print(df.isna().sum())