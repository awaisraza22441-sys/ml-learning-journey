# Pandas Session 08 — Grouping and Aggregation

## 1. groupby()

Used to divide a DataFrame into groups based on shared values in a column.

```python
df.groupby("Department")["Salary"].sum()
```

Pandas follows three steps:
1. Split data into groups.
2. Apply calculations.
3. Combine results.

## 2. Aggregation Functions

| Function | Purpose |
|---|---|
| `sum()` | Total |
| `mean()` | Average |
| `count()` | Non-missing values |
| `size()` | Total rows |
| `max()` | Maximum |
| `min()` | Minimum |

## 3. Grouping by Multiple Columns

```python
df.groupby(["Category", "Product"])["Revenue"].sum()
```

Groups data using more than one column.

## 4. Multiple Aggregations with agg()

```python
df.groupby("Category").agg({
    "Revenue": "sum",
    "Price": "mean",
    "Quantity": ["max", "count"]
})
```

## 5. Named Aggregation

```python
df.groupby("Category").agg(
    Total_Revenue=("Revenue", "sum"),
    Average_Price=("Price", "mean"),
    Maximum_Quantity=("Quantity", "max")
)
```

Allows meaningful names for calculated columns.

## Important Differences

- `count()` counts non-null values in a column.
- `size()` counts all rows in a group.
- `df["Salary"].mean()` calculates the overall average.
- `df.groupby("Department")["Salary"].mean()` calculates department-wise averages.

## Real-World Applications

- Total sales by category.
- Average salary by department.
- Number of customers by city.
- Monthly revenue reports.
- Product-wise business performance.