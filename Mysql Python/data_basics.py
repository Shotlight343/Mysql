import mysql.connector

    # Establish a connection to the MySQL database
connection = mysql.connector.connect(
        host='localhost',
        port=3306,
        user='root',
        password='kilgore454!?',
        database='yt_stats'
    )
variable1 = connection.cursor()

variable1.execute("SELECT VideoID, `Video Name`, `No. of Views` FROM videos where `No. of Views` < 500000 LIMIT 10")
first_data =  variable1.fetchall()
variable1.execute("SELECT VideoID, `Video Name`, `No. of Views` FROM videos where `Video Name` like '%TF2%' LIMIT 10")
second_data = variable1.fetchall()
variable1.execute("SELECT VideoID, `Video Name`, `No. of Views` FROM videos where `No. of Likes` < 10000 LIMIT 10")
third_data = variable1.fetchall()

print("The Output")
print(first_data)
print(second_data)
print(third_data)

# Output will look like a nested list: [(1, 'alice_w', '...'), (2, 'bob_smith', '...')]


print("\n--- 2. LOOPING THROUGH ROWS (Like scanning a table grid) ---")
for row in first_data:
    print(f"Full Row: {row}")


print("\n--- 3. EXTRACTING SPECIFIC COLUMNS BY INDEX ---")
for row in first_data:
    # Because your SQL selected: id (0), username (1), email (2)
    VideoID = row[0]
    VideoName = row[1]
    Views = row[2]
    
    print(f"Video #{VideoID} has the name: '{VideoName}' (Views: {Views})")

# Clean up connections
variable1.close()   
connection.close()
