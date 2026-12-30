# Delivery Performance Report

## Overview

A modular Python project that cleans delivery
records and analyzes daily delivery performance.

## Business Problem

A food delivery company needs to identify invalid
delivery records, calculate delivery statistics,
and monitor delayed deliveries.

## Features

- Filter missing, zero and negative delivery times
- Calculate average delivery time
- Identify fastest and slowest deliveries
- Count valid, invalid and delayed deliveries
- Organize reusable functions into Python modules

## Concepts Practiced

- Python modules and packages
- Import statements
- Functions
- List comprehensions
- Statistics module
- Data cleaning and validation

## Results

| Metric                |        Value |
| --------------------- | -----------: |
| Total records         |            8 |
| Valid deliveries      |            5 |
| Invalid records       |            3 |
| Average delivery time | 37.2 minutes |
| Fastest delivery      |   28 minutes |
| Slowest delivery      |   50 minutes |
| Delayed deliveries    |            2 |

## How to Run

```bash
python main.py
```

No external libraries are required.

## Future Improvements

- Handle empty datasets
- Read delivery records from CSV files
- Visualize delivery performance
