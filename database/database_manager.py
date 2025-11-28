# Здесь должен быть менеджер базы данных согласно README.md

import sqlite3
from datetime import datetime
from models.book import Book
from models.reader import Reader
from models.loan import Loan

class DatabaseManager:
    def __init__(self, db_path="library.db") -> None:
        self.conn = sqlite3.connect(db_path)
        self.conn.row_factory = sqlite3.Row
        self.cursor = self.conn.cursor()
        self.create_tables()

    def close(self) -> None:
        self.conn.close()

    def create_tables(self) -> None:
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS books (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                author TEXT NOT NULL,
                isbn TEXT NOT NULL,
                year INTEGER NOT NULL,
                quantity INTEGER NOT NULL,
                available INTEGER NOT NULL
            )
        """)
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS readers (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL,
                phone TEXT,
                registration_date TEXT NOT NULL
            )
        """)
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS loans (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                book_id INTEGER NOT NULL,
                reader_id INTEGER NOT NULL,
                loan_date TEXT NOT NULL,
                return_date TEXT NOT NULL,
                is_returned INTEGER NOT NULL DEFAULT 0,
                FOREIGN KEY(book_id) REFERENCES books(id),
                FOREIGN KEY(reader_id) REFERENCES readers(id)
            )
        """)
        self.conn.commit()

    # ------------------ Books ------------------
    def add_book(self, book: Book) -> int:
        self.cursor.execute(
            "INSERT INTO books (title, author, isbn, year, quantity, available) VALUES (?, ?, ?, ?, ?, ?)",
            (book.title, book.author, book.isbn, book.year, book.quantity, book.available)
        )
        self.conn.commit()
        return self.cursor.lastrowid

    def get_book_by_id(self, book_id) -> Book | None:
        self.cursor.execute("SELECT * FROM books WHERE id = ?", (book_id,))
        row = self.cursor.fetchone()
        if row:
            book = Book(row["title"], row["author"], row["isbn"], row["year"], row["quantity"])
            book.available = row["available"]
            book.id = row["id"]
            return book
        return None

    def get_all_books(self) -> list[Book]:
        self.cursor.execute("SELECT * FROM books")
        rows = self.cursor.fetchall()
        books = []
        for row in rows:
            book = Book(row["title"], row["author"], row["isbn"], row["year"], row["quantity"])
            book.available = row["available"]
            book.id = row["id"]
            books.append(book)
        return books

    def update_book(self, book_id, **kwargs) -> bool:
        if not kwargs:
            return False
        fields = ", ".join([f"{k} = ?" for k in kwargs])
        values = list(kwargs.values())
        values.append(book_id)
        self.cursor.execute(f"UPDATE books SET {fields} WHERE id = ?", values)
        self.conn.commit()
        return self.cursor.rowcount > 0

    def delete_book(self, book_id) -> bool:
        self.cursor.execute("DELETE FROM books WHERE id = ?", (book_id,))
        self.conn.commit()
        return self.cursor.rowcount > 0

    def search_books(self, query) -> list[Book]:
        self.cursor.execute(
            "SELECT * FROM books WHERE title LIKE ? OR author LIKE ?",
            (f"%{query}%", f"%{query}%")
        )
        rows = self.cursor.fetchall()
        books = []
        for row in rows:
            book = Book(row["title"], row["author"], row["isbn"], row["year"], row["quantity"])
            book.available = row["available"]
            book.id = row["id"]
            books.append(book)
        return books

    # ------------------ Readers ------------------
    def add_reader(self, reader: Reader) -> int:
        self.cursor.execute(
            "INSERT INTO readers (name, email, phone, registration_date) VALUES (?, ?, ?, ?)",
            (reader.name, reader.email, reader.phone, reader.registration_date.isoformat())
        )
        self.conn.commit()
        return self.cursor.lastrowid

    def get_reader_by_id(self, reader_id) -> Reader | None:
        self.cursor.execute("SELECT * FROM readers WHERE id = ?", (reader_id,))
        row = self.cursor.fetchone()
        if row:
            reader = Reader(row["name"], row["email"], row["phone"])
            reader.id = row["id"]
            reader.registration_date = datetime.fromisoformat(row["registration_date"])
            return reader
        return None

    def get_all_readers(self) -> list[Reader]:
        self.cursor.execute("SELECT * FROM readers")
        rows = self.cursor.fetchall()
        readers = []
        for row in rows:
            reader = Reader(row["name"], row["email"], row["phone"])
            reader.id = row["id"]
            reader.registration_date = datetime.fromisoformat(row["registration_date"])
            readers.append(reader)
        return readers

    def update_reader(self, reader_id, **kwargs) -> bool:
        if not kwargs:
            return False
        fields = ", ".join([f"{k} = ?" for k in kwargs])
        values = list(kwargs.values())
        values.append(reader_id)
        self.cursor.execute(f"UPDATE readers SET {fields} WHERE id = ?", values)
        self.conn.commit()
        return self.cursor.rowcount > 0

    def delete_reader(self, reader_id) -> bool:
        self.cursor.execute("DELETE FROM readers WHERE id = ?", (reader_id,))
        self.conn.commit()
        return self.cursor.rowcount > 0

    # ------------------ Loans ------------------
    def add_loan(self, loan: Loan) -> int:
        self.cursor.execute(
            "INSERT INTO loans (book_id, reader_id, loan_date, return_date, is_returned) VALUES (?, ?, ?, ?, ?)",
            (loan.book_id, loan.reader_id, loan.loan_date.isoformat(), loan.return_date.isoformat(), int(loan.is_returned))
        )
        self.conn.commit()
        return self.cursor.lastrowid

    def get_loan_by_id(self, loan_id) -> Loan | None:
        self.cursor.execute("SELECT * FROM loans WHERE id = ?", (loan_id,))
        row = self.cursor.fetchone()
        if row:
            loan = Loan(row["book_id"], row["reader_id"], datetime.fromisoformat(row["loan_date"]), datetime.fromisoformat(row["return_date"]))
            loan.id = row["id"]
            loan.is_returned = bool(row["is_returned"])
            return loan
        return None

    def get_all_loans(self) -> list[Loan]:
        self.cursor.execute("SELECT * FROM loans")
        rows = self.cursor.fetchall()
        loans = []
        for row in rows:
            loan = Loan(row["book_id"], row["reader_id"], datetime.fromisoformat(row["loan_date"]), datetime.fromisoformat(row["return_date"]))
            loan.id = row["id"]
            loan.is_returned = bool(row["is_returned"])
            loans.append(loan)
        return loans

    def update_loan(self, loan_id, **kwargs) -> bool:
        if not kwargs:
            return False
        fields = ", ".join([f"{k} = ?" for k in kwargs])
        values = list(kwargs.values())
        values.append(loan_id)
        self.cursor.execute(f"UPDATE loans SET {fields} WHERE id = ?", values)
        self.conn.commit()
        return self.cursor.rowcount > 0

    def get_reader_loans(self, reader_id) -> list[Loan]:
        self.cursor.execute("SELECT * FROM loans WHERE reader_id = ?", (reader_id,))
        rows = self.cursor.fetchall()
        loans = []
        for row in rows:
            loan = Loan(row["book_id"], row["reader_id"], datetime.fromisoformat(row["loan_date"]), datetime.fromisoformat(row["return_date"]))
            loan.id = row["id"]
            loan.is_returned = bool(row["is_returned"])
            loans.append(loan)
        return loans

    def get_overdue_loans(self) -> list[Loan]:
        now = datetime.now()
        self.cursor.execute("SELECT * FROM loans WHERE is_returned = 0")
        rows = self.cursor.fetchall()
        overdue = []
        for row in rows:
            return_date = datetime.fromisoformat(row["return_date"])
            if return_date < now:
                loan = Loan(row["book_id"], row["reader_id"], datetime.fromisoformat(row["loan_date"]), return_date)
                loan.id = row["id"]
                loan.is_returned = False
                overdue.append(loan)
        return overdue
