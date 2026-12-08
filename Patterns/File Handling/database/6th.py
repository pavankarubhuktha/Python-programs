
import mysql.connector

con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="M1racle@123"
)

cur = con.cursor()

cur.execute("CREATE DATABASE IF NOT EXISTS Library")
cur.execute("USE Library")

cur.execute("DROP TABLE IF EXISTS Book")

cur.execute("""
CREATE TABLE Book (
    book_id INT PRIMARY KEY,
    title VARCHAR(100),
    author VARCHAR(100),
    price DECIMAL(10,2),
    publication_year INT,
    temporary_notes VARCHAR(200)
)
""")

books = [
    (1, 'Python Programming', 'John Smith', 450, 2022, 'Old notes'),
    (2, 'Java Basics', 'James Gosling', 500, 2021, 'Reference notes'),
    (3, 'Database Systems', 'Korth', 600, 2023, 'Temporary notes'),
    (4, 'C Programming', 'Dennis Ritchie', 350, 2020, 'Extra notes')
]

sql = """
INSERT INTO Book
(book_id, title, author, price, publication_year, temporary_notes)
VALUES (%s, %s, %s, %s, %s, %s)
"""

cur.executemany(sql, books)
con.commit()

print("Book Table Before Removing Column:")

cur.execute("SELECT * FROM Book")

for row in cur.fetchall():
    print(row)

cur.execute("ALTER TABLE Book DROP COLUMN temporary_notes")

print("\nBook Table After Removing Column:")

cur.execute("SELECT * FROM Book")

for row in cur.fetchall():
    print(row)

cur.close()
con.close()

print("\nDatabase connection closed successfully.")
