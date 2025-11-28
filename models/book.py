# Здесь должна быть модель Book согласно README.md

from datetime import datetime

class Book:
    def __init__(self, title, author, isbn, year, quantity) -> None:
        if not title or not author or not isbn:
            raise ValueError("Название, автор и ISBN не могут быть пустыми")
        if year <= 0:
            raise ValueError("Год публикации должен быть положительным")
        if quantity < 0:
            raise ValueError("Количество книг не может быть отрицательным")

        self.id = None  # будет устанавливаться при добавлении в БД
        self.title = title
        self.author = author
        self.isbn = isbn
        self.year = year
        self.quantity = quantity
        self.available = quantity

    def borrow_book(self) -> bool:
        if self.available > 0:
            self.available -= 1
            return True
        return False

    def return_book(self) -> bool:
        if self.available < self.quantity:
            self.available += 1
            return True
        return False

    def is_available(self) -> bool:
        return self.available > 0

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "title": self.title,
            "author": self.author,
            "isbn": self.isbn,
            "year": self.year,
            "quantity": self.quantity,
            "available": self.available,
        }
