import sqlite3

conn = sqlite3.connect("database.db")

employees = [
    ("Pranav", "pranav@gmail.com", "1234", "Employee"),
    ("Aishwariya", "aishwariya@gmail.com", "1234", "Employee"),
    ("Rahul", "rahul@gmail.com", "1234", "Employee"),
    ("Sneha", "sneha@gmail.com", "1234", "Employee")
]

conn.executemany(
    "INSERT INTO users (name, email, password, role) VALUES (?, ?, ?, ?)",
    employees
)

conn.commit()
conn.close()

print("Employees Added")