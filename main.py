import tkinter as tk
from tkinter import messagebox
from tkinter import ttk
import sqlite3
import matplotlib.pyplot as plt

# DATABASE FUNCTIONS

def connect_db():
    conn = sqlite3.connect("tracker.db")
    return conn

# ADD EXPENSE

def add_expense():
    title = title_entry.get()
    amount = amount_entry.get()
    category = category_entry.get()
    date = date_entry.get()

    if title == "" or amount == "" or category == "" or date == "":
        messagebox.showerror("Error", "All fields are required!")
        return

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO expenses (title, amount, category, date)
    VALUES (?, ?, ?, ?)
    """, (title, amount, category, date))

    conn.commit()
    conn.close()

    messagebox.showinfo("Success", "Expense Added Successfully!")

    clear_fields()
    show_expenses()

# SHOW EXPENSES

def show_expenses():
    for row in tree.get_children():
        tree.delete(row)

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM expenses")
    rows = cursor.fetchall()

    total = 0

    for row in rows:
        tree.insert("", tk.END, values=row)
        total += row[2]

    total_label.config(text=f"Total Spending: ₹{total}")

    conn.close()

# DELETE EXPENSE

def delete_expense():
    selected_item = tree.selection()

    if not selected_item:
        messagebox.showerror("Error", "Select an expense first!")
        return

    item = tree.item(selected_item)
    expense_id = item['values'][0]

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM expenses WHERE id=?", (expense_id,))

    conn.commit()
    conn.close()

    messagebox.showinfo("Deleted", "Expense deleted successfully!")

    show_expenses()

# CLEAR FIELDS

def clear_fields():
    title_entry.delete(0, tk.END)
    amount_entry.delete(0, tk.END)
    category_entry.delete(0, tk.END)
    date_entry.delete(0, tk.END)

# GUI

root = tk.Tk()
root.title("Expense Tracker")
root.geometry("850x600")
root.config(bg="#1e1e1e")

title_label = tk.Label(root, text="Expense Tracker",
                       font=("Arial", 22, "bold"),
                       bg="#1e1e1e",
                       fg="white")
title_label.pack(pady=10)

# INPUT FRAME

input_frame = tk.Frame(root, bg="#1e1e1e")
input_frame.pack(pady=10)

# Title
tk.Label(input_frame, text="Title",
         bg="#1e1e1e", fg="white").grid(row=0, column=0, padx=10, pady=5)

title_entry = tk.Entry(input_frame, width=25)
title_entry.grid(row=0, column=1)

# Amount
tk.Label(input_frame, text="Amount",
         bg="#1e1e1e", fg="white").grid(row=1, column=0, padx=10, pady=5)

amount_entry = tk.Entry(input_frame, width=25)
amount_entry.grid(row=1, column=1)

# Category
tk.Label(input_frame, text="Category",
         bg="#1e1e1e", fg="white").grid(row=2, column=0, padx=10, pady=5)

category_entry = tk.Entry(input_frame, width=25)
category_entry.grid(row=2, column=1)

# Date
tk.Label(input_frame, text="Date",
         bg="#1e1e1e", fg="white").grid(row=3, column=0, padx=10, pady=5)

date_entry = tk.Entry(input_frame, width=25)
date_entry.grid(row=3, column=1)

#  BUTTONS

button_frame = tk.Frame(root, bg="#1e1e1e")
button_frame.pack(pady=10)

add_button = tk.Button(button_frame,
                       text="Add Expense",
                       bg="green",
                       fg="white",
                       width=15,
                       command=add_expense)

add_button.grid(row=0, column=0, padx=10)

delete_button = tk.Button(button_frame,
                          text="Delete Expense",
                          bg="red",
                          fg="white",
                          width=15,
                          command=delete_expense)

delete_button.grid(row=0, column=1, padx=10)


# TABLE

tree = ttk.Treeview(root,
                    columns=("ID", "Title", "Amount", "Category", "Date"),
                    show="headings",
                    height=15)

tree.heading("ID", text="ID")
tree.heading("Title", text="Title")
tree.heading("Amount", text="Amount")
tree.heading("Category", text="Category")
tree.heading("Date", text="Date")

tree.column("ID", width=50)
tree.column("Title", width=200)
tree.column("Amount", width=100)
tree.column("Category", width=150)
tree.column("Date", width=150)

tree.pack(pady=20)

# TOTAL LABEL

total_label = tk.Label(root,
                       text="Total Spending: ₹0",
                       font=("Arial", 16, "bold"),
                       bg="#1e1e1e",
                       fg="white")

total_label.pack(pady=10)

# LOAD DATA

show_expenses()

root.mainloop()

# PIE CHART ANALYTICS

def show_chart():

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT category, SUM(amount)
    FROM expenses
    GROUP BY category
    """)

    data = cursor.fetchall()

    conn.close()

    if not data:
        messagebox.showerror("Error", "No expense data found!")
        return

    categories = []
    amounts = []

    for row in data:
        categories.append(row[0])
        amounts.append(row[1])

    plt.figure(figsize=(7,7))

    plt.pie(
        amounts,
        labels=categories,
        autopct='%1.1f%%'
    )

    plt.title("Expense Analytics")

    plt.show()
