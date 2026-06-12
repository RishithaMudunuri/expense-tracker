import pandas as pd
import os

FILE_NAME = "expenses.csv"

def initialize_file():
    if not os.path.exists(FILE_NAME):
        df = pd.DataFrame(columns=["Date", "Category", "Amount", "Note"])
        df.to_csv(FILE_NAME, index=False)

def add_expense(date, category, amount, note=""):
    df = pd.read_csv(FILE_NAME)
    new_entry = {"Date": date, "Category": category, "Amount": amount, "Note": note}
    df = pd.concat([df, pd.DataFrame([new_entry])], ignore_index=True)
    df.to_csv(FILE_NAME, index=False)
    print("Expense added successfully!")

def view_expenses():
    df = pd.read_csv(FILE_NAME)
    if df.empty:
        print("No expenses recorded yet.")
    else:
        print(df)

def summary_by_category():
    df = pd.read_csv(FILE_NAME)
    if df.empty:
        print("No expenses recorded yet.")
    else:
        summary = df.groupby("Category")["Amount"].sum()
        print(summary)

def main():
    initialize_file()
    while True:
        print("\nExpense Tracker Menu:")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Summary by Category")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            date = input("Enter date (YYYY-MM-DD): ")
            category = input("Enter category (Food, Travel, etc.): ")
            amount = float(input("Enter amount: "))
            note = input("Enter note (optional): ")
            add_expense(date, category, amount, note)

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            summary_by_category()

        elif choice == "4":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
