import sqlite3

conn = sqlite3.connect("cricket.db")

cursor = conn.cursor()

cursor.execute ("""
                CREATE TABLE IF NOT EXISTS matches (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                team1 TEXT,
                team2 TEXT,
                score TEXT,
                status TEXT
                )
                """)

conn.commit()
conn.close()

print("Database created successfully !")