# Pandas Session 02: Loading and Saving Data

## Overview

This session focuses on loading datasets from external files, selecting useful data, and saving DataFrames in different formats.

The goal was to understand how Pandas works with real datasets instead of creating every DataFrame manually.

## Concepts Covered

- Loading CSV files using `pd.read_csv()`
- Selecting specific columns using `usecols`
- Loading a limited number of rows using `nrows`
- Creating a DataFrame from a Python dictionary
- Saving DataFrames as CSV using `to_csv()`
- Saving DataFrames as Excel using `to_excel()`
- Loading Excel files using `pd.read_excel()`
- Understanding `index=False` when saving data

## Practical Work

### Sales Dataset

Loaded a sales dataset from a CSV file and selected only the Product and Price columns, limiting the output to five rows.

### Student Dataset

Created a student dataset using a Python dictionary and converted it into a Pandas DataFrame.

Saved the dataset in two formats:

- `students_data.csv`
- `students_data.xlsx`

Finally, loaded the Excel file back into Pandas.

## Learning Outcome

I learned how to move data between Python dictionaries, Pandas DataFrames, CSV files, and Excel files.

This session introduced the basic data-loading and data-storage workflow used in data analysis.

## Tools Used

- Python
- Pandas
- CSV
- Excel