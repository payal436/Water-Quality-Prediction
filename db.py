import mysql.connector

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="payal",   # Put your MySQL password here if you have one
    database="water_quality"
)

cursor = db.cursor()

print("✅ MySQL Connected Successfully!")