import sqlite3

try:
    connection =sqlite3.connect("Jenisha_DB.db")
    cursor = connection.cursor()
    create_table_query = """
         CREATE TABLE  student(
         rollno INTEGER PRIMARY KEY AUTOINCREMENT,
         name varchar(40),
         email varchar(40),
         course varchar(40),
         cgpa decimal(10,2))
         """
    cursor.execute(create_table_query)
    connection.commit();
    print("Table created successfully")
except sqlite3.Error as error:
    print(error)
finally:
    cursor.close()
    connection.close()