
import pandas as pd

# ==========================================
# Exercise 1: Combining Rows with concat()
# ==========================================

january = pd.DataFrame({
    "Product": ["Laptop", "Mobile", "Tablet"],
    "Sales": [800, 300, 200]
})

february = pd.DataFrame({
    "Product": ["Laptop", "Mobile", "Tablet"],
    "Sales": [900, 400, 250]
})

added_data = pd.concat(
    [january, february],
    ignore_index=True
)

total_sales = added_data["Sales"].sum()

print("\n========== COMBINED MONTHLY SALES ==========")
print(added_data)
print(f"Total Sales: {total_sales}")


# ==========================================
# Exercise 2: Combining Columns with concat()
# ==========================================

names = pd.DataFrame({
    "Name": ["Ali", "Sara", "Ahmed", "Usman"]
})

marks = pd.DataFrame({
    "Marks": [85, 90, 75, 80]
})

combined_data = pd.concat([names, marks], axis=1)

avg_marks = combined_data["Marks"].mean()

print("\n========== STUDENT MARKS ==========")
print(combined_data)
print(f"Average Marks: {avg_marks}")


# ==========================================
# Exercise 3: Merging DataFrames
# ==========================================

customers = pd.DataFrame({
    "Customer_ID": [1, 2, 3, 4],
    "Name": ["Ali", "Sara", "Ahmed", "Usman"]
})

orders = pd.DataFrame({
    "Customer_ID": [1, 2, 3, 5],
    "Product": ["Laptop", "Mobile", "Tablet", "Keyboard"],
    "Amount": [800, 300, 200, 100]
})

inner_merged_data = pd.merge(
    customers, orders,
    on="Customer_ID",
    how="inner"
)

left_merged_data = pd.merge(
    customers, orders,
    on="Customer_ID",
    how="left"
)

outer_merged_data = pd.merge(
    customers, orders,
    on="Customer_ID",
    how="outer"
)

right_merged_data = pd.merge(
    customers, orders,
    on="Customer_ID",
    how="right"
)

print("\n========== INNER MERGE ==========")
print(inner_merged_data)

print("\n========== LEFT MERGE ==========")
print(left_merged_data)

print("\n========== RIGHT MERGE ==========")
print(right_merged_data)

print("\n========== OUTER MERGE ==========")
print(outer_merged_data)


# ==========================================
# Exercise 4: Combining DataFrames with join()
# ==========================================

students = pd.DataFrame({
    "Name": ["Ali", "Sara", "Ahmed"]
}, index=[1, 2, 3])

student_marks = pd.DataFrame({
    "Marks": [85, 90, 75]
}, index=[1, 2, 3])

joined_data = students.join(student_marks)

print("\n========== JOINED STUDENT DATA ==========")
print(joined_data)




