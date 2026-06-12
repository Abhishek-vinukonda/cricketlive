import sqlite3
conn = sqlite3.connect("cricket.db")
cursor = conn.cursor()

cursor.execute("""
               CREATE TABLE IF NOT EXISTS players(
               id integer PRIMARY KEY ,
               name TEXT,
               team_id INTEGER,
               role TEXT )
               """)
conn.commit()
conn.close()

print("Players Table created Successfully")