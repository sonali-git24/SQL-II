import sqlite3

# Step 1: Connect to a database (it will create the file if not there)
connection = sqlite3.connect("my_database.db")

print("Connected to SQLite database successfully!")

# Step 2: Close the connection
connection.close()
