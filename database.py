import sqlite3
connection = sqlite3.connect("maintenance.db")
cursor = connection.cursor()
cursor.execute("""
CREATE TABLE IF NOT EXISTS complaints (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    complaint TEXT NOT NULL,
    category TEXT NOT NULL,
    priority TEXT NOT NULL
)
""")
connection.commit()
connection.close()
print("Database and table created successfully!")

def view_complaints():
    connection = sqlite3.connect("maintenance.db")
    cursor = connection.cursor()
    
    cursor.execute("SELECT * FROM complaints")
    records = cursor.fetchall()

    for record in records:
        print(record)
    connection.close()
view_complaints()