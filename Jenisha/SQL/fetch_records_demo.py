import sqlite3
try:
    connection=sqlite3.connect("Jenisha_DB.db")
    cursor=connection.cursor()
    select_all_query="select name,email,course,cgpa FROM student"
    cursor.execute(select_all_query)
    result=cursor.fetchall()
    for row in result:
        print(row)
    select_names_query="select name FROM student"
    cursor.execute(select_names_query)
    names=cursor.fetchall()
    for row in names:
        print(row)
except sqlite3.Error as error:
    print(error)
finally:
    cursor.close()
    connection.close()
