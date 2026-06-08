import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

class ExpenseTracker:
    def __init__(self, csv_file="expenses.csv"):
        self.csv_file = csv_file

        try:
            self.df = pd.read_csv(csv_file)
            self.df["Amount"] = pd.to_numeric(self.df["Amount"], errors="coerce")
            self.df.dropna(subset=["Amount"], inplace=True)
        except FileNotFoundError:
            self.df = pd.DataFrame(
                columns=["Date", "Amount", "Category", "Description"]
            )

    def add_expense(self, date, amount, category, description):

        valid_categories = [
            "Food", "Transport", "Utilities",
            "Entertainment", "Shopping",
            "Health", "Other"
        ]

        if amount <= 0:
            print("Amount must be greater than 0")
            return

        if category not in valid_categories:
            print("Invalid Category")
            return

        new_row = pd.DataFrame({
            "Date": [date],
            "Amount": [float(amount)],
            "Category": [category],
            "Description": [description]
        })

        self.df = pd.concat([self.df, new_row], ignore_index=True)
        self.df.to_csv(self.csv_file, index=False)
        print("Expense Added Successfully")

    def get_summary(self):

        if self.df.empty:
            print("No data available")
            return

        total = np.sum(self.df["Amount"])
        average = np.mean(self.df["Amount"])

        print("\\n===== SUMMARY =====")
        print("Total Expense :", total)
        print("Average Expense :", round(average, 2))

    def filter_expenses(self, category=None):

        if category:
            filtered = self.df[self.df["Category"] == category]
        else:
            filtered = self.df

        print(filtered)
        return filtered

    def generate_report(self):

        if self.df.empty:
            print("No data available")
            return

        print("\\n===== REPORT =====")
        print("Total Expense :", self.df["Amount"].sum())
        print("Average Expense :", round(self.df["Amount"].mean(), 2))
        print("Highest Expense :", self.df["Amount"].max())
        print("Lowest Expense :", self.df["Amount"].min())

        print("\\nCategory Wise Expense")
        print(self.df.groupby("Category")["Amount"].sum())

    def bar_chart(self):

        if self.df.empty:
            print("No expense data available.")
            return

        category_total = self.df.groupby("Category")["Amount"].sum()

        plt.figure(figsize=(8, 5))
        category_total.plot(kind="bar")

        plt.title("Total Expense By Category")
        plt.xlabel("Category")
        plt.ylabel("Amount")
        plt.tight_layout()
        plt.show()

    def line_graph(self):

        if self.df.empty:
            print("No data available.")
            return

        self.df["Date"] = pd.to_datetime(self.df["Date"])

        daily = self.df.groupby("Date")["Amount"].sum()

        plt.figure(figsize=(8, 5))
        plt.plot(daily.index, daily.values, marker="o")

        plt.title("Expense Trend Over Time")
        plt.xlabel("Date")
        plt.ylabel("Amount")
        plt.grid(True)
        plt.tight_layout()
        plt.show()

    def pie_chart(self):

        if self.df.empty:
            print("No data available.")
            return

        category_total = self.df.groupby("Category")["Amount"].sum()

        plt.figure(figsize=(7, 7))
        plt.pie(category_total,
                labels=category_total.index,
                autopct="%1.1f%%")

        plt.title("Expense Distribution")
        plt.show()

    def histogram(self):

        if self.df.empty:
            print("No data available.")
            return

        plt.figure(figsize=(8, 5))
        sns.histplot(self.df["Amount"], bins=10, kde=True)

        plt.title("Expense Amount Frequency")
        plt.xlabel("Amount")
        plt.ylabel("Frequency")
        plt.tight_layout()
        plt.show()


tracker = ExpenseTracker()

while True:

    print("\\n===== SMART EXPENSE TRACKER =====")
    print("1. Add Expense")
    print("2. Summary")
    print("3. Filter Expense")
    print("4. Generate Report")
    print("5. Bar Chart")
    print("6. Line Graph")
    print("7. Pie Chart")
    print("8. Histogram")
    print("9. Exit")

    choice = input("Enter Choice : ")

    if choice == "1":
        date = input("Enter Date (YYYY-MM-DD): ")
        amount = float(input("Enter Amount: "))
        category = input("Enter Category: ")
        description = input("Enter Description: ")

        tracker.add_expense(
            date, amount, category, description
        )

    elif choice == "2":
        tracker.get_summary()

    elif choice == "3":
        category = input("Enter Category: ")
        tracker.filter_expenses(category)

    elif choice == "4":
        tracker.generate_report()

    elif choice == "5":
        tracker.bar_chart()

    elif choice == "6":
        tracker.line_graph()

    elif choice == "7":
        tracker.pie_chart()

    elif choice == "8":
        tracker.histogram()

    elif choice == "9":
        print("Thank You")
        break

    else:
        print("Invalid Choice")
