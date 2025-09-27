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

# Step 3: Check team details
teams = pd.read_sql("SELECT * FROM Team;", conn)
print("\nTeams:")
print(teams.head())   # show first 5 rows

# Step 4: Read Match table
matches = pd.read_sql("SELECT * FROM Match;", conn)
print("\nMatches:")
print(matches.head())

# Step 5: Matches won by Mumbai Indians (Team_Id = 7)
MI_wins = pd.read_sql("""
    SELECT * 
    FROM Match
    WHERE Match_Winner = 7;
""", conn)
print("\nMumbai Indians Wins:")
print(MI_wins.head())

# Step 6: MI wins in Seasons 8 and 9
MI_S8_S9 = pd.read_sql("""
    SELECT * 
    FROM Match
    WHERE Match_Winner = 7 AND Season_Id IN (8, 9);
""", conn)
print("\nMumbai Indians Wins in Season 8 & 9:")
print(MI_S8_S9.head())

# Step 7: Teams whose names start with 'De'
new_teams = pd.read_sql("""
    SELECT * 
    FROM Team
    WHERE Team_Name LIKE 'De%';
""", conn)
print("\nTeams starting with 'De':")
print(new_teams)

# Step 8: Minimum and Maximum win margin
min_max_margin = pd.read_sql("""
    SELECT MIN(Win_Margin) AS MinMargin, MAX(Win_Margin) AS MaxMargin
    FROM Match;
""", conn)
print("\nMinimum and Maximum Win Margin:")
print(min_max_margin)

# Step 9: Close connection
conn.close()
print("\nConnection closed.")
