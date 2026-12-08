# Pandas Session 04 — Data Selection

## Overview
This session focuses on selecting specific rows, columns, and values from a Pandas DataFrame using `loc` and `iloc`.

## Topics Covered
- Selecting a single column
- Selecting multiple columns
- Understanding Series vs DataFrame
- Selecting rows by label
- Selecting rows by position
- Selecting individual values
- Selecting rows and columns together
- Using negative positions to select the last rows
- Understanding slicing boundaries

## Key Concepts

### `loc` — Label-Based Selection
`loc` selects data using row and column labels.

```python
sales.loc[row_label, column_label]
```

Example:

```python
sales.loc[0, "Product"]
```

### `iloc` — Position-Based Selection
`iloc` selects data using integer positions.

```python
sales.iloc[row_position, column_position]
```

Example:

```python
sales.iloc[0, 2]
```

## Important Difference

| Feature | loc | iloc |
|---|---|---|
| Selection method | Labels | Integer positions |
| Ending value in a slice | Included | Excluded |
| Example | `loc[0:2]` | `iloc[0:3]` |

## Practical Importance
In Data Science, datasets often contain many rows and columns. Selecting only the required data makes analysis easier, clearer, and more efficient.

## Files
- `session_04_data_selection.py` — Practice code for this session.
- `README.md` — Session overview and key concepts.