# Pandas Session 06 – Data Cleaning

## Overview
This session focuses on data cleaning using Python Pandas. Data cleaning is an important step in Data Science because real-world datasets often contain missing values, duplicate records, and incorrect data types.

## Topics Covered

### 1. Handling Missing Values
- `isna()` / `isnull()` – Detect missing values.
- `sum()` – Count missing values.
- `fillna()` – Replace missing values.
- `dropna()` – Remove rows or columns containing missing values.
- `inplace=True` – Modify the original DataFrame directly.

### 2. Detecting and Removing Duplicates
- `duplicated()` – Identify duplicate records.
- `duplicated().sum()` – Count duplicate records.
- `duplicated(subset=[])` – Check duplicates based on selected columns.
- `drop_duplicates()` – Remove duplicate records.

### 3. Data Types and Conversion
- `dtypes` – Inspect column data types.
- `astype()` – Convert a column into another data type.
- `pd.to_numeric()` – Convert values into numeric data.
- `errors="coerce"` – Convert invalid numerical values into NaN.

## Practical Exercises
1. Detecting missing values.
2. Filling and removing missing values.
3. Identifying and removing duplicate records.
4. Converting incorrect data types.
5. Handling invalid numerical values.

## Key Learning
Data cleaning prepares raw datasets for reliable analysis and further processing.

A typical data-cleaning workflow is:

**Inspect → Identify Problems → Clean → Validate → Analyze**

## Technologies Used
- Python
- Pandas