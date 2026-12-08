
import mysql.connector

con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="M1racle@123"
)

cur = con.cursor()

cur.execute("CREATE DATABASE IF NOT EXISTS Company")
cur.execute("USE Company")

cur.execute("DROP TABLE IF EXISTS Employee")

cur.execute("""
CREATE TABLE Employee (
    EmpID INT PRIMARY KEY,
    Name VARCHAR(50),
    Designation VARCHAR(50),
    Salary DECIMAL(10,2)
)
""")

sql = """
INSERT INTO Employee (EmpID, Name, Designation, Salary)
VALUES (%s, %s, %s, %s)
"""

employees = [
    (1, 'Sahil', 'Developer', 30000),
    (2, 'Rahul', 'Manager', 50000),
    (3, 'Sneha', 'Designer', 35000),
    (4, 'Amit', 'Developer', 25000),
    (5, 'Priya', 'HR', 40000),
    (6, 'Sanket', 'Team Leader', 60000)
]

cur.executemany(sql, employees)
con.commit()

print("\n========== EMPLOYEE PAYROLL REPORT ==========")

cur.execute("""
SELECT EmpID, Name, Designation, Salary
FROM Employee
ORDER BY Salary DESC
""")

records = cur.fetchall()

print("\nID\tName\tDesignation\tSalary")
print("-" * 60)

total_salary = 0

for row in records:
    print(row[0], "\t", row[1], "\t", row[2], "\t", row[3])
    total_salary += float(row[3])

print("\nTotal Number of Employees:", len(records))
print("Total Salary Expense: Rs.", total_salary)

print("\n========== TOP 3 HIGHEST PAID EMPLOYEES ==========")

cur.execute("""
SELECT EmpID, Name, Designation, Salary
FROM Employee
ORDER BY Salary DESC
LIMIT 3
""")

top_earners = cur.fetchall()

for row in top_earners:
    print(row)

cur.close()
con.close()

print("\nDatabase connection closed successfully.")
