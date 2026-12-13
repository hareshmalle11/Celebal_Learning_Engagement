import sqlite3

connection = sqlite3.connect("data/weather.db")

cursor = connection.cursor()

# Check total records
cursor.execute("""
    SELECT COUNT(*)
    FROM weather_records
""")

print("Total records:", cursor.fetchone()[0])

# Display first five records
cursor.execute("""
    SELECT *
    FROM weather_records
    LIMIT 5
""")

for row in cursor.fetchall():
    print(row)

connection.close()