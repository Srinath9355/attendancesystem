import mysql.connector

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="srinath2006",
    database="attendance"
)

cursor = db.cursor()

cursor.execute("""
SELECT roll_no,name,encoding
FROM students
""")

records = cursor.fetchall()

print(records)

db.close()