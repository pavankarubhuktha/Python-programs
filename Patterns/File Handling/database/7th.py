
import mysql.connector

con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="M1racle@123"
)

cur = con.cursor()

cur.execute("CREATE DATABASE IF NOT EXISTS College")
cur.execute("USE College")

cur.execute("DROP TABLE IF EXISTS Student")

cur.execute("""
CREATE TABLE Student (
    student_id INT PRIMARY KEY,
    name VARCHAR(50),
    marks INT
)
""")

students = [
    (1, 'Rahul', 85),
    (2, 'Priya', 95),
    (3, 'Amit', 75),
    (4, 'Sneha', 98),
    (5, 'Sahil', 90),
    (6, 'Neha', 80)
]

sql = """
INSERT INTO Student (student_id, name, marks)
VALUES (%s, %s, %s)
"""

cur.executemany(sql, students)
con.commit()

print("\n========== STUDENT RECORDS ==========")

cur.execute("SELECT * FROM Student")

for row in cur.fetchall():
    print(row)

print("\n========== TOP 3 PERFORMING STUDENTS ==========")

cur.execute("""
SELECT student_id, name, marks
FROM Student
ORDER BY marks DESC
LIMIT 3
""")

for row in cur.fetchall():
    print(row)

cur.close()
con.close()

print("\nDatabase connection closed successfully.")
