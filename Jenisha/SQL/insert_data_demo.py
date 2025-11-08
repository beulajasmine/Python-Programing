import sqlite3

try:
    connection = sqlite3.connect("Jenisha_DB.db")
    cursor = connection.cursor()
    insert_data_query="""
       INSERT into student (name,email,course,cgpa)VALUES (?,?,?,?)     
       """
    student_data=("Jenisha","j185954@gmail.com","AIML","57.8")
    cursor.execute(insert_data_query,student_data)
    connection.commit();
    print("Student Data Inserted Successfully")
except sqlite3.Error as error:
    print(error)
finally:
        cursor.close()
        connection.close()