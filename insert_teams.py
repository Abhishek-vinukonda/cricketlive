import sqlite3
conn = sqlite3.connect("cricket.db")
cursor = conn.cursor()

cursor.execute(
"INSERT INTO teams (name , country)VALUES (? ,?)",
("INDIA","INDIA")
)
cursor.execute(
    "INSERT INTO teams(name, country)VALUES(?,?)",
    ("AUSTRALIA","AUSTRALIA")
)
cursor.execute(
    "INSERT INTO teams(name,country)VALUES(?,?)",
    ("ENGLAND","ENGLAND")
)

conn.commit()
conn.close()
print("Teams added successfully")
