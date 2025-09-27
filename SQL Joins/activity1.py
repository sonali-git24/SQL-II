# Import Necessary Libraries
import numpy as np
import pandas as pd
import sqlite3

# Setup connection with database
database = 'database.sqlite'
conn = sqlite3.connect(database)

# Display all tables inside the database
tables = pd.read_sql("""
    SELECT name
    FROM sqlite_master
    WHERE type='table'
""", conn)
print("Tables in the database:\n", tables)

# Check how Inner Join works
joined_city = pd.read_sql("""
    SELECT c.Country_Id, c.Country_Name, ci.City_Name
    FROM country c
    INNER JOIN city ci
    ON c.Country_Id = ci.Country_Id
""", conn)
print("Inner Join result:\n", joined_city)

# Check how Left Outer Join works
joined_left = pd.read_sql("""
    SELECT *
    FROM player
    LEFT JOIN season
    ON player.Player_Id = season.Man_of_the_Series
""", conn)
print("Left Join result:\n", joined_left)

# Check how Cross Join works
joined_cross = pd.read_sql("""
    SELECT c.Country_Id, c.Country_Name, ci.City_Name
    FROM country c
    CROSS JOIN city ci
""", conn)
print("Cross Join result:\n", joined_cross)

# Check how Union Clause works
union = pd.read_sql("""
    SELECT Player_Name AS Name
    FROM player
    UNION
    SELECT Team_Name AS Name
    FROM team
""", conn)
print("Union result:\n", union)

# Close the connection
conn.close()
