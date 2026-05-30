import sqlite3

conn = sqlite3.connect("patient_data.db")
cursor = conn.cursor()

cursor.execute("SELECT * FROM records")
rows = cursor.fetchall()

for row in rows:
    print(row)

conn.close()