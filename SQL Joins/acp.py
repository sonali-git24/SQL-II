# Import Necessary Libraries
import pandas as pd
import sqlite3

# Connect to the SQLite database
database = 'database.sqlite'  # your SQLite3 database file
conn = sqlite3.connect(database)

# Display all tables inside the database
tables = pd.read_sql("""
    SELECT name
    FROM sqlite_master
    WHERE type='table';
""", conn)
print("Tables in the database:\n", tables)

# -----------------------------
# INNER JOIN Example
# -----------------------------
joined_city = pd.read_sql("""
    SELECT c.Country_Id, c.Country_Name, ci.City_Name
    FROM country c
    INNER JOIN city ci
    ON c.Country_Id = ci.Country_Id;
""", conn)
print("Inner Join result:\n", joined_city)

# -----------------------------
# LEFT OUTER JOIN Example
# -----------------------------
joined_left = pd.read_sql("""
    SELECT p.Player_Id, p.Player_Name, s.Season_Year, s.Man_of_the_Series
    FROM player p
    LEFT JOIN season s
    ON p.Player_Id = s.Man_of_the_Series;
""", conn)
print("Left Join result:\n", joined_left)

# -----------------------------
# CROSS JOIN Example
# -----------------------------
joined_cross = pd.read_sql("""
    SELECT c.Country_Id, c.Country_Name, ci.City_Name
    FROM country c
    CROSS JOIN city ci;
""", conn)
print("Cross Join result:\n", joined_cross)

# -----------------------------
# UNION Example
# -----------------------------
union_result = pd.read_sql("""
    SELECT Player_Name AS Name
    FROM player
    UNION
    SELECT Team_Name AS Name
    FROM team;
""", conn)
print("Union result:\n", union_result)

# Close the connection
conn.close()
