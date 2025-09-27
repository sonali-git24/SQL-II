# Import Necessary Libraries
import pandas as pd
import sqlite3

# Setup connection with database
database = 'database2.sqlite'
conn = sqlite3.connect(database)

# Display all tables inside the database
tables = pd.read_sql("""
    SELECT name 
    FROM sqlite_master 
    WHERE type='table';
""", conn)
print("Tables in the database:\n", tables)

# Check the Team_Id of CSK
team = pd.read_sql("SELECT * FROM Team;", conn)
print("Teams:\n", team)

# Check Season_Id for the tournament in year 2015
season = pd.read_sql("SELECT * FROM Season;", conn)
print("Seasons:\n", season)

# Assuming CSK has Team_Id = 3 and Season_Id = 8 for 2015
# Fetch details of all matches played by CSK in year 2015
csk_matches_2015 = pd.read_sql("""
    SELECT Match_Id, Team_2 AS Away_Team, Toss_Winner, Match_Winner
    FROM Match
    WHERE (Team_1 = 3 OR Team_2 = 3) AND Season_Id = 8;
""", conn)
print("Matches Played By Chennai Super Kings in Year 2015:\n", csk_matches_2015)

# Fetch details of all matches won by CSK in year 2015
csk_wins = pd.read_sql("""
    SELECT *
    FROM Match
    WHERE Match_Winner = 3 AND Season_Id = 8;
""", conn)
print("Matches won by CSK in Year 2015:\n", csk_wins)

# Fetch details of all batsman scores greater than 5 in year 2015
match_runs = pd.read_sql("""
    SELECT Match_Id, Runs_Scored, Innings_No
    FROM Batsman_Scored
    WHERE Runs_Scored > 5 
    AND Match_Id IN (
        SELECT Match_Id
        FROM Match
        WHERE Season_Id = 8
    );
""", conn)
print("Matches with scored runs greater than 5 in Year 2015:\n", match_runs)

# Fetch details of matches where first innings runs were greater than average scored runs
avg_runs = pd.read_sql("""
    SELECT Match_Id, Runs_Scored, Innings_No
    FROM Batsman_Scored
    WHERE Innings_No = 1
    AND Runs_Scored > (
        SELECT AVG(Runs_Scored)
        FROM Batsman_Scored
    );
""", conn)
print("Matches with scored runs greater than average:\n", avg_runs)

# Close connection
conn.close()
