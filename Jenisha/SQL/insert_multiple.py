import sqlite3
try:
    connection=sqlite3.connect("Jenisha_DB.db")
    cursor=connection.cursor()
    insert_data_query="""
          INSERT into student(name,email,course,cgpa) VALUES (?,?,?,?)
          """
    student_records=[
        ("Jenisha","j185954@gmail.com","AIML","57.8"),
        ("Abi","a7596@gmail.com","CSE","CSE","87.9"),
        ("Rojer","r75634@gmail.com","EEE","97.9")
        ]
    cursor.executemany(insert_data_query,student_records)
    connection.commit();
    print(" All Student Records Inserted Successfully")
except sqlite3.Error as error:
    print(error)
finally:
        cursor.close()
        connection.close()