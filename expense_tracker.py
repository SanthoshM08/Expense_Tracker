import mysql.connector
import pandas as pd
import matplotlib.pyplot as plt

# -----------------------------
# Connect to MySQL
# -----------------------------
def connect():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Santhoshkumar@2204",  # <-- change to your MySQL password
        database="expense_tracker"
    )

# -----------------------------
# Add Expense
# -----------------------------
def add_expense():
    expense_date = input("Enter date (YYYY-MM-DD): ")
    category = input("Enter category (Food, Transport, Bills, etc.): ")
    amount = float(input("Enter amount: "))
    description = input("Enter description (optional): ")

    conn = connect()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO expenses (expense_date, category, amount, description)
        VALUES (%s, %s, %s, %s)
    """, (expense_date, category, amount, description))
    conn.commit()
    conn.close()
    print("✅ Expense added successfully!")

# -----------------------------
# View Expenses
# -----------------------------
def view_expenses():
    conn = connect()
    df = pd.read_sql("SELECT * FROM expenses ORDER BY expense_date DESC", conn)
    conn.close()

    if df.empty:
        print("No expenses found.")
    else:
        print("\n📋 All Expenses:")
        print(df)


# Summary by Category + Visualization

def summary_by_category():
    conn = connect()
    df = pd.read_sql("""
        SELECT category, SUM(amount) AS total
        FROM expenses
        GROUP BY category
    """, conn)
    conn.close()

    if df.empty:
        print("No expenses found.")
        return

    print("\n📊 Expense Summary by Category:")
    print(df)

    # Visualization
    plt.figure(figsize=(8,5))
    plt.bar(df['category'], df['total'], color='skyblue')
    plt.xlabel("Category")
    plt.ylabel("Total Amount Spent")
    plt.title("Spending by Category")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

# -----------------------------
# Main Menu
# ---------
def main():
    while True:
        print("\n--- Expense Tracker ---")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Summary by Category (with Graph)")
        print("4. Exit")
        choice = input("Enter your choice: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            summary_by_category()
        elif choice == "4":
            print("Exiting... ✅")
            break
        else:
            print("Invalid choice. Try again!")

if __name__ == "__main__":
    main()