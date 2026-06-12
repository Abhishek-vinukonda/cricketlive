import sqlite3
conn = sqlite3.connect("cricket.db")

cursor = conn.cursor()
cursor.execute("SELECT * FROM matches")

rows = cursor.fetchall()
print("total matches",len(rows))
for row in rows:
    print (row)

conn.close()
