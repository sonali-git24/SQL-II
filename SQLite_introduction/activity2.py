import sqlite3   # this library lets us work with SQLite

# Step 1: Connect to database (or create if it doesn’t exist)
conn = sqlite3.connect("school.db")

# Step 2: Create a cursor (like a pen to write SQL commands)
cursor = conn.cursor()

# Step 3: Create a table (only if it is not already there)
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    age INTEGER
)
""")

# Step 4: Insert some data
cursor.execute("INSERT INTO students (name, age) VALUES (?, ?)", ("Rahul", 20))
cursor.execute("INSERT INTO students (name, age) VALUES (?, ?)", ("Anita", 21))

# Step 5: Save changes
conn.commit()

# Step 6: Read back the data
cursor.execute("SELECT * FROM students")
rows = cursor.fetchall()

print("All students in database:")
for row in rows:
    print(row)

# Step 7: Close the connection
conn.close()
