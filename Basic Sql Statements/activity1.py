# Connect with sqlite database
# Import necessary libraries
import sqlite3
import pandas as pd

# Database file (make sure this file is in your working directory)
database = 'database.sqlite'

# Step 1: Connect to SQLite database
conn = sqlite3.connect(database)
print('Opened database successfully!')

# Step 2: Get all tables in the database
tables = pd.read_sql("""
    SELECT name 
    FROM sqlite_master
    WHERE type='table';
""", conn)
print("\nAll tables in the database:")
print(tables)

# Step 3: Read 'Match' table from the database into dataframe
matches = pd.read_sql("SELECT * FROM Match;", conn)

# Step 4: Print table info
print("\n'Match' Table Info:")
print(matches.info())

# Step 5: Close connection
conn.close()
print("\nConnection closed.")
