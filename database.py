import sqlite3

# Connect to database
conn = sqlite3.connect("tracker.db")

# Create cursor
cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS expenses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    amount REAL NOT NULL,
    category TEXT NOT NULL,
    date TEXT NOT NULL
)
""")

# Save changes
conn.commit()

# Close connection
conn.close()

print("Database created successfully!")
