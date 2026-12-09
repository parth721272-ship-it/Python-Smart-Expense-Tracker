# Smart Expense Tracker | Python

## Overview

Smart Expense Tracker is a Python application for recording and reviewing personal expenses. It uses a CSV file for storage and Python data-analysis and visualization libraries for summaries and charts.

## Features

- Add expenses with date, amount, category, and description.
- Save expense records to `expenses.csv`.
- Calculate total and average expenses.
- Filter expenses by category.
- Generate summary information, including high and low expense values.
- Visualize expense information with charts.

## Supported Categories

Food, Transport, Utilities, Entertainment, Shopping, Health, and Other.

## Technologies

- Python 3
- pandas
- NumPy
- Matplotlib
- Seaborn
- CSV file handling

## Repository Structure

```text
practicle-exam---smart-expence-tracker/
├── Expense_tracker.py
├── expenses.csv
└── README.md
```

## Install Dependencies

```bash
python -m pip install pandas numpy matplotlib seaborn
```

## Run

```bash
python Expense_tracker.py
```

The program reads the existing CSV file when available and creates an empty expense table if the file is not found. Keep the CSV in the working directory so saved records remain available between runs.

## Data Format

The CSV uses these columns:

```csv
Date,Amount,Category,Description
```

## Skills Demonstrated

Python programming, classes and objects, CSV handling, pandas DataFrames, NumPy calculations, data filtering, exception handling, and data visualization.

## Author

Parth Patel
