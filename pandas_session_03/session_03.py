import pandas as pd


# ==========================================
# Pandas Session 03: Inspecting Data
# ==========================================

# Load dataset
sales = pd.read_csv("pandas_session_02/sales.csv")


# Exercise 1: Preview Dataset
print("\n--- First 3 Records ---")
print(sales.head(3))

print("\n--- Last 2 Records ---")
print(sales.tail(2))

print("\n--- Default Preview ---")
print(sales.head())


# Exercise 2: Dataset Structure
print("\n--- Dataset Dimensions ---")
print(sales.shape)

print("\n--- Column Names ---")
print(sales.columns)

print("\n--- Data Types ---")
print(sales.dtypes)


# Exercise 3: Dataset Summary
print("\n--- Structural Information ---")
sales.info()

print("\n--- Numerical Summary ---")
print(sales.describe())

print("\n--- Text Column Summary ---")
print(sales.describe(include="object"))