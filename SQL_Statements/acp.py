# Project: IPL Database Analysis with SQLite + Pandas

import sqlite3
import pandas as pd

# Database file
database = 'database.sqlite'

# Step 1: Connect to database
conn = sqlite3.connect(database)
print("Connected to database successfully!")

# Step 2: Preview tables
tables = pd.read_sql("""
    SELECT name 
    FROM sqlite_master
    WHERE type='table';
""", conn)
print("\nTables in the database:")
print(tables)

# ---------------- Queries ---------------- #

# Q1: Count of matches in each season
season_matches = pd.read_sql("""
    SELECT Season_Id, COUNT(*) AS Matches_Played
    FROM Match
    GROUP BY Season_Id
    ORDER BY Season_Id;
""", conn)
print("\nNumber of matches in each season:")
print(season_matches)

# Q2: Most popular venues (venues with the most matches)
venue_matches = pd.read_sql("""
    SELECT Venue_Id, COUNT(*) AS Matches_Held
    FROM Match
    GROUP BY Venue_Id
    ORDER BY Matches_Held DESC
    LIMIT 5;
""", conn)
print("\nTop 5 venues by number of matches hosted:")
print(venue_matches)

# Q3: Players with the most 'Man of the Match' awards
mom_players = pd.read_sql("""
    SELECT Man_of_the_Match, COUNT(*) AS Awards
    FROM Match
    GROUP BY Man_of_the_Match
    ORDER BY Awards DESC
    LIMIT 5;
""", conn)
print("\nTop 5 players with the most Man of the Match awards:")
print(mom_players)

# Q4: Teams with the most wins overall
team_wins = pd.read_sql("""
    SELECT Match_Winner, COUNT(*) AS Total_Wins
    FROM Match
    WHERE Match_Winner IS NOT NULL
    GROUP BY Match_Winner
    ORDER BY Total_Wins DESC
    LIMIT 5;
""", conn)
print("\nTop 5 teams with the most wins:")
print(team_wins)

# Step 3: Close connection
conn.close()
print("\nConnection closed.")
