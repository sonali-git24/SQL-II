# Enhanced Database Exploration Project
import pandas as pd
import sqlite3

# Connect to database
conn = sqlite3.connect('database.sqlite')
print("Database opened successfully!\n")

# Display all tables
tables = pd.read_sql("SELECT name FROM sqlite_master WHERE type='table';", conn)
print("Tables in the database:\n", tables)

# Player_Match table
player_match = pd.read_sql("SELECT * FROM Player_Match;", conn)
print("\nFirst 5 rows of Player_Match table:\n", player_match.head())

# Count of missing Team_Id
missing_team = pd.read_sql("SELECT COUNT(*) AS Missing_Team_Id FROM Player_Match WHERE Team_Id IS NULL;", conn)
print("\nNumber of Player_Match rows with missing Team_Id:\n", missing_team)

# Top 5 players with most matches
top_players = pd.read_sql("""
    SELECT Player_Id, COUNT(*) AS Matches_Played
    FROM Player_Match
    GROUP BY Player_Id
    ORDER BY Matches_Played DESC
    LIMIT 5;
""", conn)
print("\nTop 5 players with most matches:\n", top_players)

# Match table
match_table = pd.read_sql("SELECT * FROM Match;", conn)
print("\nFirst 5 rows of Match table:\n", match_table.head())

# Count of missing Match_Winner
missing_winner = pd.read_sql("SELECT COUNT(*) AS Missing_Winner FROM Match WHERE Match_Winner IS NULL;", conn)
print("\nNumber of Match rows with missing Match_Winner:\n", missing_winner)

# Matches played by each team (Team_1 + Team_2)
matches_per_team = pd.read_sql("""
    SELECT Team_Id, COUNT(*) AS Matches_Played
    FROM (
        SELECT Team_1 AS Team_Id FROM Match
        UNION ALL
        SELECT Team_2 AS Team_Id FROM Match
    )
    GROUP BY Team_Id
    ORDER BY Matches_Played DESC;
""", conn)
print("\nMatches played by each team:\n", matches_per_team)

# Close connection
conn.close()
print("\nConnection closed.")
