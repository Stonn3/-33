# Здесь должно быть представление для работы с займами согласно README.md

import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime, timedelta

class LoanView(ttk.Frame):
    def __init__(self, parent, loan_controller, book_controller, reader_controller) -> None:
        super().__init__(parent)
        self.loan_controller = loan_controller
        self.book_controller = book_controller
        self.reader_controller = reader_controller
        self.create_widgets()
        self.refresh_loans()

    def create_widgets(self) -> None:
        # Форма выдачи книги
        form_frame = ttk.Frame(self)
        form_frame.pack(padx=10, pady=10, fill="x")

        ttk.Label(form_frame, text="Book ID:").grid(row=0, column=0, sticky="w")
        self.book_id_entry = ttk.Entry(form_frame)
        self.book_id_entry.grid(row=0, column=1, sticky="ew")

        ttk.Label(form_frame, text="Reader ID:").grid(row=1, column=0, sticky="w")
        self.reader_id_entry = ttk.Entry(form_frame)
        self.reader_id_entry.grid(row=1, column=1, sticky="ew")

        ttk.Label(form_frame, text="Return Date (YYYY-MM-DD):").grid(row=2, column=0, sticky="w")
        self.return_date_entry = ttk.Entry(form_frame)
        self.return_date_entry.grid(row=2, column=1, sticky="ew")

        create_button = ttk.Button(form_frame, text="Create Loan", command=self.create_loan)
        create_button.grid(row=3, column=0, columnspan=2, pady=5)

        # Таблица выдач
        self.tree = ttk.Treeview(self, columns=("ID", "Book ID", "Reader ID", "Loan Date", "Return Date", "Returned"), show="headings")
        for col in self.tree["columns"]:
            self.tree.heading(col, text=col)
        self.tree.pack(padx=10, pady=10, fill="both", expand=True)

        # Кнопка возврата
        button_frame = ttk.Frame(self)
        button_frame.pack(padx=10, pady=5)
        ttk.Button(button_frame, text="Return", command=self.return_selected).pack(side="left", padx=5)

    def refresh_loans(self) -> None:
        for i in self.tree.get_children():
            self.tree.delete(i)
        loans = self.loan_controller.get_all_loans()
        for loan in loans:
            self.tree.insert("", "end", values=(loan.id, loan.book_id, loan.reader_id, loan.loan_date, loan.return_date, loan.is_returned))

    def create_loan(self) -> None:
        try:
            book_id = int(self.book_id_entry.get())
            reader_id = int(self.reader_id_entry.get())
            return_date = datetime.strptime(self.return_date_entry.get(), "%Y-%m-%d")
            loan_date = datetime.now()
            self.loan_controller.create_loan(book_id, reader_id, loan_date, return_date)
            self.refresh_loans()
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def return_selected(self) -> None:
        selected = self.tree.selection()
        if not selected:
            return
        for item in selected:
            loan_id = self.tree.item(item)["values"][0]
            self.loan_controller.return_book(loan_id)
        self.refresh_loans()
