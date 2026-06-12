import sqlite3
conn = sqlite3.connect("cricket.db")
cursor = conn.cursor()

cursor.execute("""
               CREATE TABLE IF NOT EXISTS teams(
               id INTEGER PRIMARY KEY AUTOINCREMENT,
               name TEXT,
               country tEXT )
               """)
conn.commit()
conn.close()
print("Teams table created")
