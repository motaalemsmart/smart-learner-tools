import json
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
      (1,'منى علي','mona@example.test'),(2,'عمر حسن','omar@example.test'),(3,'سلمى أحمد','salma@example.test');
    INSERT INTO loans VALUES
      (1,1,3,'2026-12-01','2026-12-10',NULL),
      (2,2,4,'2026-12-05','2026-12-15','2026-12-14'),
      (3,1,1,'2026-12-12','2026-12-26',NULL);
    """)
    return db


def lesson_queries_from_page():
    html = HTML_PATH.read_text(encoding="utf-8")
    literals = re.findall(r'\bcode:("(?:\\.|[^"\\])*")', html)
    return [json.loads(literal) for literal in literals]


class SQLLabTests(unittest.TestCase):
    def setUp(self):
        self.db = new_database()

    def tearDown(self):
        self.db.close()

    def test_page_contains_19_lessons_and_back_link(self):
        html = HTML_PATH.read_text(encoding="utf-8")
        self.assertEqual(len(lesson_queries_from_page()), 19)
        self.assertIn("https://motaalemsmart.wordpress.com/learn-programming/", html)
        self.assertIn("initSqlJs", html)
        self.assertIn("function runSQL()", html)
        self.assertIn("loadProgress()", html)
        self.assertIn("function saveProgress()", html)
        self.assertIn("function clearProgress()", html)
        self.assertIn("catch{return new Set();}", html)
        self.assertIn("done.add(current);saveProgress();", html)
        self.assertIn("answers={};clearProgress();", html)

    def test_actual_page_examples_execute_in_order(self):
        queries = lesson_queries_from_page()
        self.assertEqual(len(queries), 19)
        for lesson_number, sql in enumerate(queries, start=1):
            with self.subTest(lesson=lesson_number):
                self.db.executescript(sql)

    def test_foreign_key_rejects_unknown_member(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.db.execute(
                "INSERT INTO loans(member_id,book_id,loan_date,due_date) "
                "VALUES(999,1,'2026-12-22','2026-12-29')"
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

    def test_final_project_button_targets_nineteenth_lesson(self):
        html = HTML_PATH.read_text(encoding="utf-8")
        match = re.search(r"\$\('project'\)\.onclick=\(\)=>show\((\d+)\)", html)
        self.assertIsNotNone(match)
        self.assertEqual(int(match.group(1)), 18)


if __name__ == "__main__":
    unittest.main()
