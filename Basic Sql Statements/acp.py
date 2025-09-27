# After-class project: Explore IPL database using SQLite + Pandas

import sqlite3
import pandas as pd

# Database file (must be in the same folder as this program)
database = 'database.sqlite'

# Step 1: Connect to SQLite database
conn = sqlite3.connect(database)
print('Database connected successfully!')

# Step 2: Show all tables in the database
tables = pd.read_sql("""
    SELECT name 
    FROM sqlite_master
    WHERE type='table';
""", conn)
print("\nAll tables available in the database:")
print(tables)

# Step 3: Read 'Team' table
teams = pd.read_sql("SELECT * FROM Team;", conn)
print("\nTeams:")
print(teams.head())

# Step 4: Total number of matches played by each team
matches_played = pd.read_sql("""
    SELECT Team.Team_Name, COUNT(*) AS Matches_Played
    FROM Match
    JOIN Team ON Match.Team_1 = Team.Team_Id OR Match.Team_2 = Team.Team_Id
    GROUP BY Team.Team_Name
    ORDER BY Matches_Played DESC;
""", conn)
print("\nTotal matches played by each team:")
print(matches_played)

# Step 5: Top 5 biggest win margins
biggest_wins = pd.read_sql("""
    SELECT Match_Id, Win_Margin, Team.Team_Name AS Winner
    FROM Match
    JOIN Team ON Match.Match_Winner = Team.Team_Id
    ORDER BY Win_Margin DESC
    LIMIT 5;
""", conn)
print("\nTop 5 biggest wins by margin:")
print(biggest_wins)

# Step 6: Close connection
conn.close()
print("\nConnection closed.")
