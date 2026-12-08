# Pandas Session 04
# Topic: Selecting Data with loc and iloc

import pandas as pd

# Load the sales dataset
sales = pd.read_csv("pandas_session_02/sales.csv")


# --------------------------------------------------
# 1. Selecting Columns
# --------------------------------------------------

# Select a single column (returns a Series)
product_column = sales.loc[:, "Product"]
print(product_column)

# Select multiple columns (returns a DataFrame)
selected_columns = sales.loc[:, ["Product", "Price"]]
print(selected_columns)

# Check the result types
print(type(product_column))
print(type(selected_columns))


# --------------------------------------------------
# 2. Selecting Rows
# --------------------------------------------------

# Select the first row using its label
print(sales.loc[0])

# Select the first row using its position
print(sales.iloc[0])

# Select the first three rows using iloc
print(sales.iloc[0:3])

# Select rows with labels 0 to 2 using loc
print(sales.loc[0:2])


# --------------------------------------------------
# 3. Selecting Specific Values
# --------------------------------------------------

# Select Product from the first row
print(sales.loc[0, "Product"])

# Select a value using row and column positions
print(sales.iloc[0, 2])

# Select rows and named columns
print(sales.loc[0:2, ["Product", "Price"]])

# Select rows and columns by position
print(sales.iloc[0:3, 0:2])


# --------------------------------------------------
# 4. More Selection Practice
# --------------------------------------------------

# Select the last two rows
print(sales.iloc[-2:])

# Select Product and Quantity from all rows
print(sales.loc[:, ["Product", "Quantity"]])

# Select Product from rows with labels 1 to 4
print(sales.loc[1:4, "Product"])

# Select rows at positions 1 to 3
# and columns at positions 0 to 2
print(sales.iloc[1:4, 0:3])