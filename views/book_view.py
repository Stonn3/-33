# Здесь должно быть представление для работы с книгами согласно README.md

import tkinter as tk
from tkinter import ttk, messagebox

class BookView(ttk.Frame):
    def __init__(self, parent, book_controller) -> None:
        super().__init__(parent)
        self.book_controller = book_controller
        self.create_widgets()
        self.refresh_books()

    def create_widgets(self) -> None:
        # Форма добавления книги
        form_frame = ttk.Frame(self)
        form_frame.pack(padx=10, pady=10, fill="x")

        ttk.Label(form_frame, text="Title:").grid(row=0, column=0, sticky="w")
        self.title_entry = ttk.Entry(form_frame)
        self.title_entry.grid(row=0, column=1, sticky="ew")

        ttk.Label(form_frame, text="Author:").grid(row=1, column=0, sticky="w")
        self.author_entry = ttk.Entry(form_frame)
        self.author_entry.grid(row=1, column=1, sticky="ew")

        ttk.Label(form_frame, text="ISBN:").grid(row=2, column=0, sticky="w")
        self.isbn_entry = ttk.Entry(form_frame)
        self.isbn_entry.grid(row=2, column=1, sticky="ew")

        ttk.Label(form_frame, text="Year:").grid(row=3, column=0, sticky="w")
        self.year_entry = ttk.Entry(form_frame)
        self.year_entry.grid(row=3, column=1, sticky="ew")

        ttk.Label(form_frame, text="Quantity:").grid(row=4, column=0, sticky="w")
        self.quantity_entry = ttk.Entry(form_frame)
        self.quantity_entry.grid(row=4, column=1, sticky="ew")

        add_button = ttk.Button(form_frame, text="Add Book", command=self.add_book)
        add_button.grid(row=5, column=0, columnspan=2, pady=5)

        # Поиск книги
        search_frame = ttk.Frame(self)
        search_frame.pack(padx=10, pady=5, fill="x")
        ttk.Label(search_frame, text="Search:").pack(side="left")
        self.search_entry = ttk.Entry(search_frame)
        self.search_entry.pack(side="left", fill="x", expand=True)
        ttk.Button(search_frame, text="Go", command=self.refresh_books).pack(side="left")

        # Таблица книг
        self.tree = ttk.Treeview(self, columns=("ID", "Title", "Author", "ISBN", "Year", "Quantity", "Available"), show="headings")
        for col in self.tree["columns"]:
            self.tree.heading(col, text=col)
        self.tree.pack(padx=10, pady=10, fill="both", expand=True)

        # Кнопки для выдачи/возврата/удаления
        button_frame = ttk.Frame(self)
        button_frame.pack(padx=10, pady=5)
        ttk.Button(button_frame, text="Borrow", command=self.borrow_selected).pack(side="left", padx=5)
        ttk.Button(button_frame, text="Return", command=self.return_selected).pack(side="left", padx=5)
        ttk.Button(button_frame, text="Delete", command=self.delete_selected).pack(side="left", padx=5)

    def refresh_books(self) -> None:
        for i in self.tree.get_children():
            self.tree.delete(i)
        query = self.search_entry.get()
        books = self.book_controller.search_books(query) if query else self.book_controller.get_all_books()
        for book in books:
            self.tree.insert("", "end", values=(book.id, book.title, book.author, book.isbn, book.year, book.quantity, book.available))

    def add_book(self) -> None:
        try:
            title = self.title_entry.get()
            author = self.author_entry.get()
            isbn = self.isbn_entry.get()
            year = int(self.year_entry.get())
            quantity = int(self.quantity_entry.get())
            self.book_controller.add_book(title, author, isbn, year, quantity)
            self.refresh_books()
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def delete_selected(self) -> None:
        selected = self.tree.selection()
        if not selected:
            return
        for item in selected:
            book_id = self.tree.item(item)["values"][0]
            self.book_controller.delete_book(book_id)
        self.refresh_books()

    def borrow_selected(self) -> None:
        selected = self.tree.selection()
        if not selected:
            return
        for item in selected:
            book_id = self.tree.item(item)["values"][0]
            self.book_controller.borrow_book(book_id)
        self.refresh_books()

    def return_selected(self) -> None:
        selected = self.tree.selection()
        if not selected:
            return
        for item in selected:
            book_id = self.tree.item(item)["values"][0]
            self.book_controller.return_book(book_id)
        self.refresh_books()
