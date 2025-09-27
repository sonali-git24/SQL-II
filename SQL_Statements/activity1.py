# Connect with sqlite database
# Import necessary libraries
import sqlite3
import pandas as pd

# Database file (make sure this file exists in your working directory)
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

# Step 3: Read 'Match' table into a dataframe
matches = pd.read_sql("SELECT * FROM Match;", conn)
print("\nFirst 5 rows of Match table:")
print(matches.head())

# ---------------- Queries ---------------- #

# Q1: Average Win Margin of all winning teams for Season 9
result1 = pd.read_sql("""
    SELECT Match_Winner, AVG(Win_Margin) AS Avg_Win_Margin
    FROM Match
    WHERE Season_Id = 9
    GROUP BY Match_Winner
    ORDER BY Avg_Win_Margin;
""", conn)
print("\nAverage Win Margin of winners in Season 9:")
print(result1)

# Q2: Count of venues for Season 9
result2 = pd.read_sql("""
    SELECT COUNT(DISTINCT Venue_Id) AS Venue_Count
    FROM Match
    WHERE Season_Id = 9;
""", conn)
print("\nNumber of unique venues in Season 9:")
print(result2)

# Q3: Minimum, Maximum, and Average Win Margin + Total Man of the Match players
result3 = pd.read_sql("""
    SELECT 
        MIN(Win_Margin) AS MinMargin, 
        MAX(Win_Margin) AS MaxMargin, 
        AVG(Win_Margin) AS AvgMargin, 
        COUNT(DISTINCT Man_of_the_Match) AS Total_MOM_Players
    FROM Match;
""", conn)
print("\nWin Margin Stats + Total unique Man of the Match players:")
print(result3)

# Q4: Total Win_Margin of all winners in Season 9
result4 = pd.read_sql("""
    SELECT SUM(Win_Margin) AS Total_Win_Margin
    FROM Match
    WHERE Season_Id = 9;
""", conn)
print("\nTotal Win Margin of all matches in Season 9:")
print(result4)

# Step 4: Close connection
conn.close()
print("\nConnection closed.")
