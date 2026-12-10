# Pandas Session 05 — Filtering and Sorting

## Overview
This session focuses on filtering DataFrame records using conditions and arranging data using sorting operations.

## Topics Covered

- Boolean filtering
- Comparison operators
- Filtering with multiple conditions
- AND (`&`), OR (`|`), and NOT (`~`)
- Sorting using `sort_values()`
- Ascending and descending order
- Sorting by multiple columns
- Sorting using `sort_index()`
- Combining filtering and sorting

## Key Concepts

### 1. Boolean Filtering

Select rows that satisfy a particular condition.

```python
sales[sales["Price"] > 500]
```

### 2. Multiple Conditions

AND — both conditions must be true.

```python
sales[(sales["Price"] > 500) & (sales["Quantity"] > 5)]
```

OR — at least one condition must be true.

```python
sales[(sales["Price"] < 200) | (sales["Price"] > 1000)]
```

### 3. Sorting Values

Ascending order:

```python
sales.sort_values("Price", ascending=True)
```

Descending order:

```python
sales.sort_values("Price", ascending=False)
```

### 4. Multiple-Column Sorting

```python
sales.sort_values(
    by=["Category", "Price"],
    ascending=[True, False]
)
```

The first column is the primary sorting key. The second column determines the order within matching values of the first column.

### 5. Combining Operations

```python
sales[sales["Price"] > 500].sort_values(
    "Quantity",
    ascending=False
)
```

This filters products first and then sorts the filtered result.

## Practical Importance

Filtering and sorting are essential operations in Data Analysis. They help identify specific records, compare products, investigate sales performance, and prepare datasets for further analysis.

## Files

- `session_05_filtering_sorting.py` — Practical code and exercises.
- `README.md` — Session overview and reference.