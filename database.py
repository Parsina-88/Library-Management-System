import sqlite3
import os

from datetime import datetime


BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DATA_DIR = os.path.join(BASE_DIR, "data")

DB_PATH = os.path.join(DATA_DIR, "library.db")


def connect():
    os.makedirs(DATA_DIR, exist_ok=True)

    connection = sqlite3.connect(DB_PATH)

    connection.execute("PRAGMA foreign_keys = ON")

    return connection


def initialize_database():

    with connect() as connection:

        cursor = connection.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS books (

                id INTEGER PRIMARY KEY AUTOINCREMENT,

                code TEXT UNIQUE NOT NULL,

                title TEXT NOT NULL,

                author TEXT NOT NULL

            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS loans (

                id INTEGER PRIMARY KEY AUTOINCREMENT,

                book_id INTEGER NOT NULL,

                borrower TEXT NOT NULL,

                loan_date TEXT NOT NULL,

                due_date TEXT NOT NULL,

                return_date TEXT,

                FOREIGN KEY (book_id)
                REFERENCES books(id)
                ON DELETE RESTRICT

            )
        """)


# -----------------------------------
# BOOK OPERATIONS
# -----------------------------------

def add_book(code, title, author):

    with connect() as connection:

        cursor = connection.cursor()

        cursor.execute("""
            INSERT INTO books (code, title, author)

            VALUES (?, ?, ?)
        """, (code, title, author))


def get_books(search=""):

    with connect() as connection:

        cursor = connection.cursor()

        cursor.execute("""
            SELECT

                books.id,
                books.code,
                books.title,
                books.author,

                CASE

                    WHEN loans.id IS NULL
                    THEN 'Available'

                    ELSE 'Borrowed'

                END

            FROM books

            LEFT JOIN loans

            ON books.id = loans.book_id

            AND loans.return_date IS NULL

            WHERE

                books.code LIKE ?

                OR books.title LIKE ?

                OR books.author LIKE ?

            ORDER BY books.id DESC

        """, (
            f"%{search}%",
            f"%{search}%",
            f"%{search}%"
        ))

        return cursor.fetchall()


def get_book(book_id):

    with connect() as connection:

        cursor = connection.cursor()

        cursor.execute("""
            SELECT id, code, title, author

            FROM books

            WHERE id = ?
        """, (book_id,))

        return cursor.fetchone()


def update_book(book_id, code, title, author):

    with connect() as connection:

        cursor = connection.cursor()

        cursor.execute("""
            UPDATE books

            SET

                code = ?,
                title = ?,
                author = ?

            WHERE id = ?

        """, (code, title, author, book_id))


def delete_book(book_id):

    with connect() as connection:

        cursor = connection.cursor()

        cursor.execute("""
            DELETE FROM books

            WHERE id = ?
        """, (book_id,))


# -----------------------------------
# LOAN OPERATIONS
# -----------------------------------

def borrow_book(book_id, borrower, loan_date, due_date):

    with connect() as connection:

        cursor = connection.cursor()

        cursor.execute("""
            SELECT id

            FROM loans

            WHERE book_id = ?

            AND return_date IS NULL

        """, (book_id,))

        if cursor.fetchone():

            raise ValueError("This book is already borrowed.")

        cursor.execute("""
            INSERT INTO loans (

                book_id,
                borrower,
                loan_date,
                due_date

            )

            VALUES (?, ?, ?, ?)

        """, (
            book_id,
            borrower,
            loan_date,
            due_date
        ))


def return_book(book_id):

    with connect() as connection:

        cursor = connection.cursor()

        return_date = datetime.now().strftime("%Y-%m-%d")

        cursor.execute("""
            UPDATE loans

            SET return_date = ?

            WHERE book_id = ?

            AND return_date IS NULL

        """, (return_date, book_id))

        if cursor.rowcount == 0:

            raise ValueError("This book is not currently borrowed.")


def get_loan(book_id):

    with connect() as connection:

        cursor = connection.cursor()

        cursor.execute("""
            SELECT

                borrower,
                loan_date,
                due_date

            FROM loans

            WHERE book_id = ?

            AND return_date IS NULL

        """, (book_id,))

        return cursor.fetchone()


def get_loan_history():

    with connect() as connection:

        cursor = connection.cursor()

        cursor.execute("""
            SELECT

                books.code,
                books.title,
                loans.borrower,
                loans.loan_date,
                loans.due_date,
                loans.return_date

            FROM loans

            JOIN books

            ON loans.book_id = books.id

            ORDER BY loans.id DESC

        """)

        return cursor.fetchall()


# -----------------------------------
# STATISTICS
# -----------------------------------

def get_statistics():

    with connect() as connection:

        cursor = connection.cursor()

        cursor.execute("SELECT COUNT(*) FROM books")

        total_books = cursor.fetchone()[0]

        cursor.execute("""
            SELECT COUNT(*)

            FROM loans

            WHERE return_date IS NULL

        """)

        borrowed_books = cursor.fetchone()[0]

        available_books = total_books - borrowed_books

        cursor.execute("""
            SELECT COUNT(*)

            FROM loans

            WHERE return_date IS NOT NULL

        """)

        returned_books = cursor.fetchone()[0]

        return (
            total_books,
            available_books,
            borrowed_books,
            returned_books
        )