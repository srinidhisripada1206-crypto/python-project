import sqlite3

con = sqlite3.connect("student.db")
cur = con.cursor()

cur.execute("""CREATE TABLE IF NOT EXISTS student (id INTEGER PRIMARY KEY, name TEXT, age INTEGER, course TEXT)""")

cur.execute("INSERT INTO student VALUES (1, 'Neha', 20, 'Python')")
cur.execute("INSERT INTO student VALUES (2, 'Rahul', 21, 'Java')")
cur.execute("INSERT INTO student VALUES (3, 'Anu', 19, 'C++')")
con.commit()

print("Student Records:")
cur.execute("SELECT * FROM student")
for row in cur.fetchall():
    print(row)

cur.execute("UPDATE student SET age = 22 WHERE id = 2")
con.commit()

print("\nAfter Update:")
cur.execute("SELECT * FROM student")
for row in cur.fetchall():
    print(row)

cur.execute("DELETE FROM student WHERE id = 3")
con.commit()

print("\nAfter Delete:")
cur.execute("SELECT * FROM student")
for row in cur.fetchall():
    print(row)

con.close()