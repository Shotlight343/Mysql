import mysql.connector

try: 
    # Establish a connection to the MySQL database
    connection = mysql.connector.connect(
        host='localhost',
        port=3306,
        user='root',
        password='kilgore454!?',
        database='yt_stats'
    )

    if connection.is_connected():
        print("Successfully connected to the database.")

        cursor = connection.cursor()

        cursor.execute("SELECT * FROM videos;")
        records = cursor.fetchall()
      
    print("\n--- Rows inside your table ---")
    for row in records:
        print (row)
    
    
except mysql.connector.Error as  e:
    print(f"Error: {e}")

finally:
    if 'connection' in locals() and connection.is_connected():
        cursor.close()
        connection.close()
        print("MySQL connection is closed.")