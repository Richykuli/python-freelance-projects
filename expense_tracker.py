"""
Expense Tracker (Command-Line)
---------------------------------
A simple CLI tool to log expenses, view your history, and see totals by category.
Data is saved to a CSV file so it persists between runs.

Usage:
    python expense_tracker.py
"""

import csv
import os
from datetime import date

FILE_NAME = "expenses.csv"


def initialize_file():
    """Create the CSV file with headers if it doesn't exist yet."""
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["date", "category", "description", "amount"])


def add_expense():
    category = input("Category (e.g. Food, Transport, Data): ").strip()
    description = input("Description: ").strip()

    while True:
        amount_input = input("Amount: ").strip()
        try:
            amount = float(amount_input)
            break
        except ValueError:
            print("Please enter a valid number.")

    today = date.today().isoformat()

    with open(FILE_NAME, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([today, category, description, amount])

    print(f"Added: {category} - {description} - {amount}\n")


def view_expenses():
    if not os.path.exists(FILE_NAME):
        print("No expenses recorded yet.\n")
        return

    with open(FILE_NAME, "r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = list(reader)

    if not rows:
        print("No expenses recorded yet.\n")
        return

    print("\n--- All Expenses ---")
    for row in rows:
        print(f"{row['date']} | {row['category']:<12} | {row['description']:<20} | {row['amount']}")
    print()


def view_totals_by_category():
    if not os.path.exists(FILE_NAME):
        print("No expenses recorded yet.\n")
        return

    totals = {}

    with open(FILE_NAME, "r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            category = row["category"]
            amount = float(row["amount"])
            totals[category] = totals.get(category, 0) + amount

    if not totals:
        print("No expenses recorded yet.\n")
        return

    print("\n--- Totals by Category ---")
    for category, total in totals.items():
        print(f"{category}: {total:.2f}")
    grand_total = sum(totals.values())
    print(f"\nGrand Total: {grand_total:.2f}\n")


def main():
    initialize_file()

    while True:
        print("=== Expense Tracker ===")
        print("1. Add expense")
        print("2. View all expenses")
        print("3. View totals by category")
        print("4. Exit")

        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            view_totals_by_category()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice, try again.\n")


if __name__ == "__main__":
    main()
