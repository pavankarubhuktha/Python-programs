
import mysql.connector

con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="M1racle@123"
)

cur = con.cursor()

cur.execute("CREATE DATABASE IF NOT EXISTS Company")

cur.execute("USE Company")

cur.execute("""
CREATE TABLE IF NOT EXISTS Employee (
    EmpID INT PRIMARY KEY,
    FirstName VARCHAR(50),
    LastName VARCHAR(50),
    Designation VARCHAR(50),
    Salary DECIMAL(10,2)
)
""")

cur.execute("DELETE FROM Employee")

sql = """
INSERT INTO Employee
(EmpID, FirstName, LastName, Designation, Salary)
VALUES (%s, %s, %s, %s, %s)
"""

employees = [
    (1, 'Sahil', 'Patil', 'Developer', 30000),
    (2, 'Suresh', 'Deshmukh', 'Manager', 40000),
    (3, 'Sneha', 'Shah', 'Developer', 35000),
    (4, 'Samir', 'Joshi', 'Developer', 32000),
    (5, 'Sunil', 'Kadam', 'Developer', 28000),
    (6, 'Sanket', 'Thorat', 'Developer', 25000)
]

cur.executemany(sql, employees)
con.commit()

print("Employee Records Before Update:")
cur.execute("SELECT * FROM Employee")

for row in cur.fetchall():
    print(row)

update_query = """
UPDATE Employee
SET Salary = Salary + 1000
WHERE Designation = 'Developer'
AND FirstName LIKE 'S%'
AND LastName LIKE '%T'
"""

cur.execute(update_query)
con.commit()

print("\nEmployee Records After Update:")
cur.execute("SELECT * FROM Employee")

for row in cur.fetchall():
    print(row)

cur.close()
con.close()

print("\nDatabase connection closed successfully.")
