import mysql.connector

    # Establish a connection to the MySQL database
connection = mysql.connector.connect(
        host='localhost',
        port=3306,
        user='root',
        password='kilgore454!?',
        database='yt_stats'
    )

cursor = connection.cursor()

cursor.execute("SELECT * FROM creators where CreatorsName = 'EyeSpy';")
all_rows = cursor.fetchall()

print(f"--- Displaying All Data (Total Rows: {len(all_rows)}) ---")

for row in all_rows:
    print(row)

cursor.close()
connection.close()
