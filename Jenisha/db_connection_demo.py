import sqlite3
try:
    #connect to the database
    connection=sqlite3.connect("Jenisha_DB.db")
    cursor=connection.cursor()

    #select and print data
    cursor.execute("SELECT*FROM student")
    print("students  in the database:")
    for row in cursor.fetchall():
        print(row)
except sqlite3.Error as e:
    print(f"SQLite error code: {e}")
finally:
    if connection:
        connection.close()