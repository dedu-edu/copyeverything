import sqlite3
con = sqlite3.connect("student_data.db")
cur = con.cursor()

cur.execute("""SELECT * FROM students""")
print(cur.fetchall())
con.commit()
con.close()