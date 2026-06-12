import sqlite3
conn = sqlite3.connect("cricket.db")
cursor = conn.cursor()

cursor.execute("""
               INSERT INTO matches(team1,team2,score,status)
               VALUES('INDIA','PAKISTHAN','N/A','Upcomming')
               """)
conn.commit()
conn.close()
print("Data added successfully")