# Inventory Data Validation

## Overview

A Python mini-project that validates and processes
warehouse inventory records using exception handling.

## Business Problem

Warehouse inventory records may contain missing values,
invalid text, zero quantities and negative quantities.
This project identifies invalid records and generates
a summary of valid inventory receipts.

## Features

- Convert numerical strings to integers
- Reject invalid, zero and negative quantities
- Handle multiple exceptions
- Track processed records
- Calculate total and average inventory quantity
- Handle empty datasets safely

## Concepts Practiced

- Try, except, else and finally
- Raising exceptions
- Data validation
- Loops and lists
- Conditional statements

## Results

| Metric           | Value |
| ---------------- | ----: |
| Total records    |     9 |
| Valid records    |     5 |
| Invalid records  |     4 |
| Total inventory  |   120 |
| Average quantity |  24.0 |

## How to Run

```bash
python inventory_validation.py
```

## Future Improvements

- Read inventory records from CSV files
- Record reasons for rejected transactions
- Export validation reports
