import pandas as pd

# ==========================================
# Exercise 1: Department Salary Analysis
# ==========================================

data = {
    "Department": ["IT", "HR", "IT", "Finance", "HR", "Finance"],
    "Employee": ["Ali", "Sara", "Ahmed", "Usman", "Ayesha", "Bilal"],
    "Salary": [50000, 40000, 60000, 55000, 45000, 65000]
}

df = pd.DataFrame(data)

print("\n--- Total Salary by Department ---")
print(df.groupby("Department")["Salary"].sum())

print("\n--- Average Salary by Department ---")
print(df.groupby("Department")["Salary"].mean())

print("\n--- Employee Count by Department ---")
print(df.groupby("Department")["Employee"].count())


# ==========================================
# Exercise 2: Sales Analysis
# ==========================================

data = {
    "Product": ["Laptop", "Mobile", "Tablet", "Laptop", "Mobile", "Tablet"],
    "Category": ["Electronics", "Electronics", "Accessories",
                 "Electronics", "Electronics", "Accessories"],
    "Price": [800, 300, 200, 900, 400, 250],
    "Quantity": [2, 5, 4, 1, 3, 6]
}

sales = pd.DataFrame(data)

sales["Revenue"] = sales["Price"] * sales["Quantity"]

print("\n--- Total Store Revenue ---")
print(sales["Revenue"].sum())

print("\n--- Revenue by Category ---")
print(sales.groupby("Category")["Revenue"].sum())

print("\n--- Average Price by Category ---")
print(sales.groupby("Category")["Price"].mean())

print("\n--- Product Count by Category ---")
print(sales.groupby("Category")["Product"].count())


# ==========================================
# Exercise 3: Grouping by Multiple Columns
# ==========================================

print("\n--- Revenue by Category and Product ---")
print(sales.groupby(["Category", "Product"])["Revenue"].sum())


# ==========================================
# Exercise 4: Multiple Aggregations
# ==========================================

print("\n--- Category-wise Business Report ---")

report = sales.groupby("Category").agg(
    Total_Revenue=("Revenue", "sum"),
    Average_Price=("Price", "mean"),
    Maximum_Quantity=("Quantity", "max"),
    Transactions=("Quantity", "count")
)

print(report)
