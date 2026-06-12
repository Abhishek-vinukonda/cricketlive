import sqlite3
conn = sqlite3.connect("cricket.db")
cursor= conn.cursor()

cursor.execute("""INSERT INTO players(name,team_id,role)VALUES("jesprit bhumrah",4,"bowler")"""
              
)
conn.commit()
conn.close()