# Import necessary libraries
import pandas as pd
import sqlite3

# Setup a connection with database
database = 'database.sqlite'
conn = sqlite3.connect(database)

# Display all tables in the database
tables = pd.read_sql("""
    SELECT name 
    FROM sqlite_master 
    WHERE type='table';
""", conn)
print("Tables in the database:\n", tables)

# Aliasing and joins
match_details = pd.read_sql("""
    SELECT 
        m.Season_Id, 
        m.Match_Id,  
        v.Venue_Name, 
        c.City_Name, 
        t.Team_Name AS Winner
    FROM Match AS m
    INNER JOIN Venue AS v ON m.Venue_Id = v.Venue_Id
    INNER JOIN City AS c ON v.City_Id = c.City_Id
    INNER JOIN Team AS t ON m.Match_Winner = t.Team_Id;
""", conn)

print("Match details:\n", match_details)

# Close the connection
conn.close()
