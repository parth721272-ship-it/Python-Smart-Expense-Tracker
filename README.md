# Smart Expense Tracker

## Project Overview

Smart Expense Tracker ek Python based project che je user na daily expenses manage karva mate banavyo che.

Aa project ma user:

* Expense add kari shake che
* Expense data CSV file ma save thay che
* Total ane Average expense joi shake che
* Category wise expense filter kari shake che
* Complete report generate kari shake che
* Bar Chart, Line Graph, Pie Chart ane Histogram joi shake che

Aa project ma Python ni niche ni libraries no use thay che:

* Pandas
* NumPy
* Matplotlib
* Seaborn

---

## Features

### 1. Add Expense

User date, amount, category ane description enter kari ne navo expense add kari shake che.

### 2. Summary

Total expense ane average expense calculate kare che.

### 3. Filter Expense

Category wise expenses batave che.

### 4. Generate Report

Report ma niche ni details batave che:

* Total Expense
* Average Expense
* Highest Expense
* Lowest Expense
* Category Wise Expense

### 5. Bar Chart

Category wise total expense nu bar chart batave che.

### 6. Line Graph

Date wise expense trend batave che.

### 7. Pie Chart

Expense distribution percentage ma batave che.

### 8. Histogram

Expense amount ni frequency batave che.

---

## Project Structure

```text
SmartExpenseTracker/
│
├── smart_expense_tracker.py
├── expenses.csv
└── README.md
```

---

## CSV File Format

```csv
Date,Amount,Category,Description
2026-01-01,250,Food,Lunch
2026-01-02,100,Transport,Bus Ticket
2026-01-03,500,Shopping,T Shirt
```

---

## Installation

Required libraries install karva mate:

```bash
pip install pandas numpy matplotlib seaborn
```

---

## Run Project

Terminal ma command run karo:

```bash
python smart_expense_tracker.py
```

---

## Valid Categories

Project ma niche ni categories supported che:

* Food
* Transport
* Utilities
* Entertainment
* Shopping
* Health
* Other

---

## Technologies Used

### Python

Main programming language.

### Pandas

CSV file read ane manage karva mate.

### NumPy

Total ane Average expense calculate karva mate.

### Matplotlib

Charts create karva mate.

### Seaborn

Histogram visualization mate.

---

## Learning Concepts

Aa project ma niche na concepts cover thay che:

* Object Oriented Programming (OOP)
* Class and Object
* Constructor
* File Handling
* CSV Operations
* Pandas DataFrame
* NumPy Functions
* Exception Handling
* Data Visualization

---

## Sample Output

```text
===== SMART EXPENSE TRACKER =====

1. Add Expense
2. Summary
3. Filter Expense
4. Generate Report
5. Bar Chart
6. Line Graph
7. Pie Chart
8. Histogram
9. Exit
```

---

## Future Improvements

* Monthly Report
* Expense Budget Limit
* User Login System
* Export PDF Report
* GUI using Tkinter
* Database Integration using SQLite

---

## Author

Smart Expense Tracker Project

Created using Python, Pandas, NumPy, Matplotlib and Seaborn.
