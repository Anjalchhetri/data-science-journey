# Daily Expense Report

## Overview

A Python mini-project that reads expense records
from a text file, validates the data, calculates
statistics and generates a separate report file.

## Features

- Read numerical data from text files
- Handle invalid and missing values
- Reject zero and negative expenses
- Calculate total, average, highest and lowest expenses
- Handle empty datasets
- Generate an automated expense report

## Concepts Practiced

- File handling
- Data cleaning and validation
- Exception handling
- Loops and conditional statements
- Statistical calculations
- F-strings

## Results

| Metric          |    Value |
| --------------- | -------: |
| Total records   |        9 |
| Valid records   |        5 |
| Invalid records |        4 |
| Total expenses  | Rs. 3100 |
| Average expense |  Rs. 620 |
| Highest expense | Rs. 1200 |
| Lowest expense  |  Rs. 250 |

## How to Run

```bash
python expense_report.py
```

The program reads `expenses.txt` and generates
`expense_report.txt`.

## Future Improvements

- Support CSV and Excel files
- Categorize expenses
- Handle missing input files
- Visualize expense trends
