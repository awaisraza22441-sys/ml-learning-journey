# Pandas Session 05
# Topic: Filtering and Sorting Data

import pandas as pd

# Load the sales dataset
sales = pd.read_csv("pandas_session_02/sales.csv")


# --------------------------------------------------
# 1. Basic Filtering
# --------------------------------------------------

# Products with price greater than 500
print(sales[sales["Price"] > 500])

# Products with quantity less than 10
print(sales[sales["Quantity"] < 10])

# Products with price equal to 500
print(sales[sales["Price"] == 500])

# Products with price not equal to 500
print(sales[sales["Price"] != 500])


# --------------------------------------------------
# 2. Filtering with Multiple Conditions
# --------------------------------------------------

# AND: Both conditions must be true
print(sales[
    (sales["Price"] > 500) &
    (sales["Quantity"] > 5)
])

# OR: At least one condition must be true
print(sales[
    (sales["Price"] < 200) |
    (sales["Price"] > 1000)
])

# Multiple conditions
print(sales[
    (sales["Quantity"] >= 10) &
    (sales["Price"] < 500)
])


# --------------------------------------------------
# 3. Sorting Data
# --------------------------------------------------

# Sort prices from lowest to highest
print(sales.sort_values("Price", ascending=True))

# Sort prices from highest to lowest
print(sales.sort_values("Price", ascending=False))

# Sort quantities from highest to lowest
print(sales.sort_values("Quantity", ascending=False))


# --------------------------------------------------
# 4. Filtering and Sorting Together
# --------------------------------------------------

# Filter products with price greater than 500
filtered_sales = sales[sales["Price"] > 500]

# Sort filtered products by price
print(filtered_sales.sort_values("Price", ascending=False))


# --------------------------------------------------
# 5. Sorting by Multiple Columns
# --------------------------------------------------

# Category in ascending order
# Price in descending order
print(sales.sort_values(
    by=["Category", "Price"],
    ascending=[True, False]
))


# --------------------------------------------------
# 6. Sorting by Index
# --------------------------------------------------

# Sort rows according to their index
print(sales.sort_index())

# Sort index in descending order
print(sales.sort_index(ascending=False))


# --------------------------------------------------
# 7. Final Practice
# --------------------------------------------------

# Price greater than 300 AND quantity less than 10
print(sales[
    (sales["Price"] > 300) &
    (sales["Quantity"] < 10)
])

# Price less than 200 OR quantity greater than 15
print(sales[
    (sales["Price"] < 200) |
    (sales["Quantity"] > 15)
])

# Filter by price and sort by quantity
print(
    sales[sales["Price"] > 500]
    .sort_values("Quantity", ascending=False)
)

import pandas as pd

# Load the sales dataset
sales = pd.read_csv("pandas_session_02/sales.csv")


# --------------------------------------------------
# 1. Basic Filtering
# --------------------------------------------------

# Products with price greater than 500
print(sales[sales["Price"] > 500])

# Products with quantity less than 10
print(sales[sales["Quantity"] < 10])

# Products with price equal to 500
print(sales[sales["Price"] == 500])

# Products with price not equal to 500
print(sales[sales["Price"] != 500])


# --------------------------------------------------
# 2. Filtering with Multiple Conditions
# --------------------------------------------------

# AND: Both conditions must be true
print(sales[
    (sales["Price"] > 500) &
    (sales["Quantity"] > 5)
])

# OR: At least one condition must be true
print(sales[
    (sales["Price"] < 200) |
    (sales["Price"] > 1000)
])

# Multiple conditions
print(sales[
    (sales["Quantity"] >= 10) &
    (sales["Price"] < 500)
])


# --------------------------------------------------
# 3. Sorting Data
# --------------------------------------------------

# Sort prices from lowest to highest
print(sales.sort_values("Price", ascending=True))

# Sort prices from highest to lowest
print(sales.sort_values("Price", ascending=False))

# Sort quantities from highest to lowest
print(sales.sort_values("Quantity", ascending=False))


# --------------------------------------------------
# 4. Filtering and Sorting Together
# --------------------------------------------------

# Filter products with price greater than 500
filtered_sales = sales[sales["Price"] > 500]

# Sort filtered products by price
print(filtered_sales.sort_values("Price", ascending=False))


# --------------------------------------------------
# 5. Sorting by Multiple Columns
# --------------------------------------------------

# Category in ascending order
# Price in descending order
print(sales.sort_values(
    by=["Category", "Price"],
    ascending=[True, False]
))


# --------------------------------------------------
# 6. Sorting by Index
# --------------------------------------------------

# Sort rows according to their index
print(sales.sort_index())

# Sort index in descending order
print(sales.sort_index(ascending=False))


# --------------------------------------------------
# 7. Final Practice
# --------------------------------------------------

# Price greater than 300 AND quantity less than 10
print(sales[
    (sales["Price"] > 300) &
    (sales["Quantity"] < 10)
])

# Price less than 200 OR quantity greater than 15
print(sales[
    (sales["Price"] < 200) |
    (sales["Quantity"] > 15)
])

# Filter by price and sort by quantity
print(
    sales[sales["Price"] > 500]
    .sort_values("Quantity", ascending=False)
)