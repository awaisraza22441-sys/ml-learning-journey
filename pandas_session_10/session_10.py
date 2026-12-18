import pandas as pd

# ==========================================
# PART 1: TEXT OPERATIONS
# ==========================================

data = {
    "Name": [" ali ", "SARA ", " ahmed", "USMAN"],
    "City": ["lahore", "KARACHI", "islamabad", "multan"],
    "Email": [
        "ALI@GMAIL.COM",
        "sara@gmail.com",
        "AHMED@GMAIL.COM",
        "usman@yahoo.com"
    ]
}

df = pd.DataFrame(data)

# Cleaning text
df["Name"] = df["Name"].str.strip()
df["Name"] = df["Name"].str.title()
df["City"] = df["City"].str.title()
df["Email"] = df["Email"].str.lower()

# Filtering Gmail customers
gmail_customers = df[df["Email"].str.contains("gmail")]

print("Cleaned Customer Data:")
print(df)

print("\nGmail Customers:")
print(gmail_customers)


# ==========================================
# PART 2: TEXT SPLITTING AND SEARCHING
# ==========================================

data = {
    "Full_Name": ["Ali Khan", "Sara Ahmed", "Usman Malik", "Ayesha Noor"],
    "Department": [
        "Computer Science",
        "Data Science",
        "Computer Science",
        "Mathematics"
    ],
    "Email": [
        "ali@gmail.com",
        "sara@yahoo.com",
        "usman@gmail.com",
        "ayesha@gmail.com"
    ]
}

df = pd.DataFrame(data)

# Splitting full names
df[["First_Name", "Last_Name"]] = (
    df["Full_Name"].str.split(" ", expand=True)
)

# Formatting names
df["First_Name"] = df["First_Name"].str.title()
df["Last_Name"] = df["Last_Name"].str.title()

# Filtering employees
cs_employees = df[
    df["Department"].str.contains("computer science", case=False)
]

gmail_employees = df[
    df["Email"].str.contains("gmail", case=False)
]

# Replacing department names
df["Department"] = df["Department"].str.replace(
    "Computer Science", "CS"
)

print("\nEmployee Data:")
print(df)

print("\nComputer Science Employees:")
print(cs_employees)

print("\nGmail Employees:")
print(gmail_employees)


# ==========================================
# PART 3: DATETIME OPERATIONS
# ==========================================

data = {
    "Customer": ["Ali", "Sara", "Ahmed", "Usman", "Ayesha"],
    "Order_Date": [
        "2026-01-15",
        "2026-02-20",
        "2026-03-10",
        "2026-04-05",
        "2026-02-25"
    ],
    "Amount": [800, 300, 500, 700, 600]
}

df = pd.DataFrame(data)

# Converting dates
df["Order_Date"] = pd.to_datetime(df["Order_Date"])

# Extracting date information
df["Year"] = df["Order_Date"].dt.year
df["Month"] = df["Order_Date"].dt.month
df["Day"] = df["Order_Date"].dt.day
df["Weekday"] = df["Order_Date"].dt.day_name()

# Monthly sales
total_sales = df.groupby(
    df["Order_Date"].dt.month
)["Amount"].sum()

# Filtering orders
filtered_orders = df[
    df["Order_Date"] > "2026-02-01"
]

print("\nDateTime Data:")
print(df)

print("\nMonthly Sales:")
print(total_sales)

print("\nOrders After February 1:")
print(filtered_orders)


# ==========================================
# PART 4: PRACTICAL DATETIME ANALYSIS
# ==========================================

data = {
    "Order_ID": [101, 102, 103, 104, 105, 106],
    "Customer": ["Ali", "Sara", "Ahmed", "Usman", "Ayesha", "Bilal"],
    "Order_Date": [
        "2026-01-15",
        "2026-02-20",
        "2026-01-25",
        "2026-03-10",
        "2026-02-05",
        "2026-03-18"
    ],
    "Amount": [800, 300, 500, 700, 600, 900]
}

df = pd.DataFrame(data)

# Date conversion
df["Order_Date"] = pd.to_datetime(df["Order_Date"])

# Extracting information
df["Month_Name"] = df["Order_Date"].dt.month_name()
df["Year"] = df["Order_Date"].dt.year

# Monthly analysis
monthly_sales = df.groupby("Month_Name")["Amount"].sum()

avg_monthly_sales = df.groupby("Month_Name")["Amount"].mean()

# February orders
filtered_orders = df[
    (df["Order_Date"].dt.month == 2) &
    (df["Order_Date"].dt.year == 2026)
]

# Finding highest-value order
highest_order = df.sort_values(
    "Amount",
    ascending=False
)

highest_purchasing_customer = highest_order.iloc[0]["Customer"]

print("\nMonthly Sales:")
print(monthly_sales)

print("\nAverage Monthly Sales:")
print(avg_monthly_sales)

print("\nFebruary Orders:")
print(filtered_orders)

print("\nHighest Purchasing Customer:")
print(highest_purchasing_customer)
