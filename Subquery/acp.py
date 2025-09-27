# Import necessary libraries
import pandas as pd
import sqlite3

# Setup connection with SQLite database
database = 'database2.sqlite'  # your SQLite database
conn = sqlite3.connect(database)

# 1. Display all tables
tables = pd.read_sql("""
    SELECT name 
    FROM sqlite_master 
    WHERE type='table';
""", conn)
print("Tables in the database:\n", tables, "\n")

# 2. Show all teams
teams = pd.read_sql("SELECT * FROM Team;", conn)
print("Teams:\n", teams, "\n")

# 3. Show all seasons
seasons = pd.read_sql("SELECT * FROM Season;", conn)
print("Seasons:\n", seasons, "\n")

# 4. CSK matches in 2015 (Assuming Team_Id = 3, Season_Id = 8)
csk_matches_2015 = pd.read_sql("""
    SELECT Match_Id, Team_1, Team_2, Toss_Winner, Match_Winner
    FROM Match
    WHERE (Team_1 = 3 OR Team_2 = 3) AND Season_Id = 8;
""", conn)
print("CSK Matches in 2015:\n", csk_matches_2015, "\n")

# 5. CSK wins in 2015
csk_wins = pd.read_sql("""
    SELECT *
    FROM Match
    WHERE Match_Winner = 3 AND Season_Id = 8;
""", conn)
print("CSK Wins in 2015:\n", csk_wins, "\n")

# 6. Batsman scores > 5 in 2015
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
print("Batsman scores > 5 in 2015:\n", match_runs, "\n")

# 7. Matches with first innings runs > average
avg_runs = pd.read_sql("""
    SELECT Match_Id, Runs_Scored, Innings_No
    FROM Batsman_Scored
    WHERE Innings_No = 1
      AND Runs_Scored > (
          SELECT AVG(Runs_Scored)
          FROM Batsman_Scored
      );
""", conn)
print("Matches with first innings runs > average:\n", avg_runs, "\n")

# 8. Match details with team names
match_details = pd.read_sql("""
    SELECT m.Match_Id, m.Season_Id, t1.Team_Name AS Team_1, t2.Team_Name AS Team_2,
           m.Toss_Winner, t3.Team_Name AS Match_Winner
    FROM Match AS m
    INNER JOIN Team AS t1 ON m.Team_1 = t1.Team_Id
    INNER JOIN Team AS t2 ON m.Team_2 = t2.Team_Id
    INNER JOIN Team AS t3 ON m.Match_Winner = t3.Team_Id
    WHERE m.Season_Id = 8
      AND (t1.Team_Name = 'CSK' OR t2.Team_Name = 'CSK');
""", conn)
print("Match details with team names:\n", match_details, "\n")

# 9. Count CSK wins
csk_win_count = pd.read_sql("""
    SELECT COUNT(*) AS CSK_Wins
    FROM Match
    WHERE Match_Winner = 3 AND Season_Id = 8;
""", conn)
print("Total CSK Wins in 2015:\n", csk_win_count, "\n")

# Close connection
conn.close()
