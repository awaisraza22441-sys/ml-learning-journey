# Pandas Session 10 – Text and DateTime Operations

## Overview
This session covers text manipulation and DateTime operations in Pandas. These techniques are important for cleaning real-world datasets and analyzing information involving dates.

## Topics Covered

### 1. Text Operations
- `.str.strip()` – Removes unnecessary spaces.
- `.str.lower()` – Converts text to lowercase.
- `.str.upper()` – Converts text to uppercase.
- `.str.title()` – Capitalizes the first letter of each word.
- `.str.replace()` – Replaces specified text.
- `.str.contains()` – Searches for specific text.
- `.str.split()` – Splits text into separate parts.
- `expand=True` – Returns split values in separate columns.

### 2. DateTime Operations
- `pd.to_datetime()` – Converts values into DateTime format.
- `.dt.year` – Extracts the year.
- `.dt.month` – Extracts the month number.
- `.dt.day` – Extracts the day.
- `.dt.day_name()` – Returns the weekday name.
- `.dt.month_name()` – Returns the month name.
- `.dt.strftime()` – Formats dates as strings.

### 3. Practical Data Analysis
Applied these operations to:
- Clean customer information.
- Separate full names into first and last names.
- Filter customers using email addresses.
- Extract information from order dates.
- Calculate monthly sales and average order values.
- Filter orders by date.
- Identify the customer with the highest-value order.

## Key Learning

- `.str` is used for string operations on Pandas Series.
- `.dt` is used for DateTime operations.
- `expand=True` allows split values to become separate columns.
- DateTime conversion makes date-based filtering and analysis possible.
- Sorting the complete DataFrame preserves relationships between columns.

## Tools Used
- Python
- Pandas

## Learning Progress
Completed Pandas Session 10: Text and DateTime Operations.