
import mysql.connector

con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="M1racle@123"
)

cur = con.cursor()

cur.execute("CREATE DATABASE IF NOT EXISTS Company")
cur.execute("USE Company")

cur.execute("DROP TABLE IF EXISTS Employees")

cur.execute("""
CREATE TABLE Employees (
    employee_id INT PRIMARY KEY,
    name VARCHAR(50),
    department_id INT,
    salary DECIMAL(10,2)
)
""")

employees = [
    (1, 'Rahul', 101, 60000),
    (2, 'Priya', 101, 70000),
    (3, 'Amit', 102, 40000),
    (4, 'Sneha', 102, 45000),
    (5, 'Sahil', 103, 80000),
    (6, 'Neha', 103, 90000),
    (7, 'Rohan', 104, 50000)
]

sql = """
INSERT INTO Employees
(employee_id, name, department_id, salary)
VALUES (%s, %s, %s, %s)
"""

cur.executemany(sql, employees)
con.commit()

print("\n========== EMPLOYEE RECORDS ==========")

cur.execute("SELECT * FROM Employees")

for row in cur.fetchall():
    print(row)

print("\n========== DEPARTMENTS WITH AVERAGE SALARY GREATER THAN 50000 ==========")

cur.execute("""
SELECT department_id, AVG(salary)
FROM Employees
GROUP BY department_id
HAVING AVG(salary) > 50000
""")

for row in cur.fetchall():
    print("Department ID:", row[0], "Average Salary:", row[1])

cur.close()
con.close()

print("\nDatabase connection closed successfully.")
