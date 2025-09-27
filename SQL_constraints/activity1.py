# Connect with SQLite database and create a table
import sqlite3
import pandas as pd

# Step 1: Connect to database
conn = sqlite3.connect('database.sqlite')
print("Opened database successfully!")

# Step 2: Create a new table CLASS_10 (if it doesn't exist)
conn.execute('''
    CREATE TABLE IF NOT EXISTS CLASS_10 (
        SNO INT PRIMARY KEY NOT NULL,
        Roll_No INT NOT NULL,
        Name TEXT NOT NULL,
        AGE INT DEFAULT 15,
        GENDER TEXT NOT NULL,
        Email_ID TEXT NOT NULL,
        Contact_No REAL NOT NULL
    );
''')
print("Table created successfully!")

# Step 3: Insert 3 sample records
conn.execute("INSERT INTO CLASS_10 (SNO, Roll_No, Name, AGE, GENDER, Email_ID, Contact_No) VALUES (1, 1, 'Allen', 14, 'Male', 'allen@gmail.com', 8080900)")
conn.execute("INSERT INTO CLASS_10 (SNO, Roll_No, Name, AGE, GENDER, Email_ID, Contact_No) VALUES (2, 2, 'Aishaa', 14, 'Female', 'aish@gmail.com', 9080900)")
conn.execute("INSERT INTO CLASS_10 (SNO, Roll_No, Name, AGE, GENDER, Email_ID, Contact_No) VALUES (3, 3, 'Jeff', 15, 'Male', 'jeff@gmail.com', 9900900)")

# Step 4: Commit the changes
conn.commit()
print("Records inserted successfully!")

# Step 5: Display all tables in the database
tables = pd.read_sql("SELECT name FROM sqlite_master WHERE type='table';", conn)
print("\nTables in database:")
print(tables)

# Step 6: Read data from CLASS_10 table
class_10d = pd.read_sql("SELECT * FROM CLASS_10;", conn)
print("\nCLASS_10 table data:")
print(class_10d)

# Step 7: Close the connection
conn.close()
print("\nConnection closed.")
