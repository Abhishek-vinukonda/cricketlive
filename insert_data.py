import sqlite3
conn = sqlite3.connect("cricket.db")
cursor = conn.cursor()

cursor.execute("""
               INSERT INTO MATCHES (team1,team2,score,status)
               VALUES ('RCB','SRH','180/4','Live')
               """)

cursor.execute("""
               INSERT INTO MATCHES (team1,team2,score,status)
               VALUES('MI','CSK','110/2','Completed')
               """)

cursor.execute("""
               INSERT INTO MATCHES(team1,team2,score,status)
               VALUES('INDIA','AUSTRALIA','N/A','Upcoming')
               """)


conn.commit()
conn.close()

print("Data inserted successfully")