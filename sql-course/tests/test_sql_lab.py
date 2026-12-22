import re
import sqlite3
import unittest
from pathlib import Path

HTML_PATH = Path(__file__).resolve().parents[1] / "index.html"


def new_database():
    db = sqlite3.connect(":memory:")
    db.execute("PRAGMA foreign_keys = ON")
    db.executescript("""
    CREATE TABLE authors(author_id INTEGER PRIMARY KEY,name TEXT NOT NULL,country TEXT);
    CREATE TABLE books(
      book_id INTEGER PRIMARY KEY,
      title TEXT NOT NULL,
      author_id INTEGER,
      published_year INTEGER,
      available INTEGER NOT NULL DEFAULT 1 CHECK(available IN (0,1)),
      FOREIGN KEY(author_id) REFERENCES authors(author_id)
    );
    CREATE TABLE members(member_id INTEGER PRIMARY KEY,full_name TEXT NOT NULL,email TEXT UNIQUE);
    CREATE TABLE loans(
      loan_id INTEGER PRIMARY KEY,
      member_id INTEGER NOT NULL,
      book_id INTEGER NOT NULL,
      loan_date TEXT NOT NULL,
      due_date TEXT NOT NULL,
      returned_at TEXT,
      FOREIGN KEY(member_id) REFERENCES members(member_id),
      FOREIGN KEY(book_id) REFERENCES books(book_id)
    );
    INSERT INTO authors VALUES
      (1,'نجيب محفوظ','مصر'),(2,'أحمد خالد توفيق','مصر'),(3,'جبران خليل جبران','لبنان');
    INSERT INTO books VALUES
      (1,'بين القصرين',1,1956,1),(2,'قصر الشوق',1,1957,1),
      (3,'يوتوبيا',2,2008,1),(4,'رجال في الشمس',3,1963,0),
      (5,'كتاب بلا سنة نشر',2,NULL,1);
    INSERT INTO members VALUES
      (1,'منى علي','mona@example.test'),(2,'عمر حسن','omar@example.test'),
      (3,'سلمى أحمد','salma@example.test');
    INSERT INTO loans VALUES
      (1,1,3,'2026-12-01','2026-12-10',NULL),
      (2,2,4,'2026-12-05','2026-12-15','2026-12-14'),
      (3,1,1,'2026-12-12','2026-12-26',NULL);
    """)
    return db


LESSON_QUERIES = [
    "SELECT 'مرحبًا بك في SQL' AS message; SELECT COUNT(*) AS books_count FROM books;",
    "SELECT name, type FROM sqlite_master WHERE type = 'table' ORDER BY name;",
    """CREATE TABLE IF NOT EXISTS sql_types_demo (id INTEGER PRIMARY KEY,title TEXT NOT NULL,rating REAL,notes BLOB);
    INSERT OR IGNORE INTO sql_types_demo (id,title,rating) VALUES (1,'SQL basics',4.5);
    SELECT * FROM sql_types_demo;""",
    "PRAGMA foreign_keys; PRAGMA table_info(books); PRAGMA foreign_key_list(books);",
    """SELECT a.name AS author, COUNT(b.book_id) AS books_count FROM authors a
    LEFT JOIN books b ON b.author_id = a.author_id
    GROUP BY a.author_id, a.name ORDER BY books_count DESC;""",
    "SELECT sqlite_version() AS sqlite_version; SELECT 'المتعلم الذكي' AS academy;",
    """CREATE TABLE IF NOT EXISTS categories (category_id INTEGER PRIMARY KEY,name TEXT NOT NULL UNIQUE);
    INSERT OR IGNORE INTO categories (category_id,name) VALUES (1,'تعليم');
    SELECT * FROM categories;""",
    """INSERT OR IGNORE INTO authors (author_id,name,country) VALUES (4,'نجيب محفوظ','مصر');
    SELECT * FROM authors WHERE author_id = 4;""",
    "SELECT title, published_year, available FROM books; SELECT DISTINCT country FROM authors;",
    """SELECT title, published_year FROM books
    WHERE published_year >= 2000 AND available = 1 ORDER BY published_year DESC;""",
    "SELECT title FROM books WHERE title LIKE '%تعلم%'; SELECT title FROM books WHERE published_year IS NULL;",
    "SELECT title, published_year FROM books ORDER BY published_year DESC, book_id ASC LIMIT 5;",
    """SELECT book_id,title,available FROM books WHERE book_id = 3;
    UPDATE books SET available = 0 WHERE book_id = 3;
    SELECT book_id,title,available FROM books WHERE book_id = 3;""",
    """SELECT books.title, authors.name AS author FROM books
    JOIN authors ON authors.author_id = books.author_id ORDER BY books.title;""",
    """SELECT authors.name, COUNT(books.book_id) AS books_count FROM authors
    LEFT JOIN books ON books.author_id = authors.author_id
    GROUP BY authors.author_id, authors.name
    HAVING COUNT(books.book_id) >= 1 ORDER BY books_count DESC;""",
    """SELECT title FROM books
    WHERE author_id IN (SELECT author_id FROM authors WHERE country = 'مصر');
    SELECT name AS item FROM authors UNION SELECT title AS item FROM books;""",
    """CREATE INDEX IF NOT EXISTS idx_books_author ON books(author_id);
    EXPLAIN QUERY PLAN SELECT title FROM books WHERE author_id = 1;""",
    """BEGIN TRANSACTION;
    UPDATE books SET available = 0 WHERE book_id = 1;
    SELECT book_id,title,available FROM books WHERE book_id = 1;
    ROLLBACK;
    SELECT book_id,title,available FROM books WHERE book_id = 1;""",
    """SELECT books.title, members.full_name, loans.due_date FROM loans
    JOIN books ON books.book_id = loans.book_id
    JOIN members ON members.member_id = loans.member_id
    WHERE loans.returned_at IS NULL ORDER BY loans.due_date ASC;""",
]


class SQLLabTests(unittest.TestCase):
    def setUp(self):
        self.db = new_database()

    def tearDown(self):
        self.db.close()

    def test_all_19_lesson_examples_execute(self):
        for lesson_number, sql in enumerate(LESSON_QUERIES, start=1):
            with self.subTest(lesson=lesson_number):
                self.db.executescript(sql)

    def test_foreign_key_rejects_unknown_member(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.db.execute(
                "INSERT INTO loans(member_id,book_id,loan_date,due_date) VALUES(999,1,'2026-12-22','2026-12-29')"
            )

    def test_library_report_returns_only_active_loans(self):
        rows = self.db.execute(
            """SELECT books.title, members.full_name
            FROM loans
            JOIN books ON books.book_id = loans.book_id
            JOIN members ON members.member_id = loans.member_id
            WHERE loans.returned_at IS NULL
            ORDER BY loans.due_date"""
        ).fetchall()
        self.assertEqual(len(rows), 2)
        self.assertEqual(rows[0][1], "منى علي")

    def test_page_has_19_steps_and_back_link(self):
        html = HTML_PATH.read_text(encoding="utf-8")
        self.assertEqual(len(re.findall(r'\\{title:"', html)), 19)
        self.assertIn("https://motaalemsmart.wordpress.com/learn-programming/", html)
        self.assertIn("initSqlJs", html)
        self.assertIn("function runSQL()", html)
        self.assertIn("localStorage", html)


if __name__ == "__main__":
    unittest.main()
