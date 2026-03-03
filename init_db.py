import sqlite3

conn = sqlite3.connect("database.db")

conn.execute("""
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT,
    password TEXT,
    role TEXT
)
""")

conn.execute("""
INSERT INTO users (name, email, password, role)
VALUES ('Admin', 'admin@gmail.com', '1234', 'Admin')
""")
conn.execute("""
CREATE TABLE assets (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    category TEXT,
    serial_number TEXT,
    purchase_date TEXT,
    warranty_expiry TEXT,
    status TEXT DEFAULT 'Available'
)
""")
conn.execute("""
CREATE TABLE allocation (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    asset_id INTEGER,
    user_id INTEGER,
    allocation_date TEXT,
    return_date TEXT,
    FOREIGN KEY (asset_id) REFERENCES assets(id),
    FOREIGN KEY (user_id) REFERENCES users(id)
)
""")
conn.commit()
conn.close()

print("Database Created Successfully")