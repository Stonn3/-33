# Главное окно приложения согласно README.md

import tkinter as tk
from tkinter import ttk
from views.book_view import BookView
from views.reader_view import ReaderView
from views.loan_view import LoanView

class MainWindow(tk.Tk):
    def __init__(self, book_controller, reader_controller, loan_controller) -> None:
        super().__init__()
        self.title("Library System")
        self.geometry("900x600")

        tab_control = ttk.Notebook(self)
        tab_control.pack(expand=1, fill="both")

        # Вкладки
        book_tab = BookView(tab_control, book_controller)
        reader_tab = ReaderView(tab_control, reader_controller)
        loan_tab = LoanView(tab_control, loan_controller, book_controller, reader_controller)

        tab_control.add(book_tab, text="Books")
        tab_control.add(reader_tab, text="Readers")
        tab_control.add(loan_tab, text="Loans")
