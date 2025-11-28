# Здесь должно быть представление для работы с читателями согласно README.md

import tkinter as tk
from tkinter import ttk, messagebox

class ReaderView(ttk.Frame):
    def __init__(self, parent, reader_controller) -> None:
        super().__init__(parent)
        self.reader_controller = reader_controller
        self.create_widgets()
        self.refresh_readers()

    def create_widgets(self) -> None:
        # Форма добавления читателя
        form_frame = ttk.Frame(self)
        form_frame.pack(padx=10, pady=10, fill="x")

        ttk.Label(form_frame, text="Name:").grid(row=0, column=0, sticky="w")
        self.name_entry = ttk.Entry(form_frame)
        self.name_entry.grid(row=0, column=1, sticky="ew")

        ttk.Label(form_frame, text="Email:").grid(row=1, column=0, sticky="w")
        self.email_entry = ttk.Entry(form_frame)
        self.email_entry.grid(row=1, column=1, sticky="ew")

        ttk.Label(form_frame, text="Phone:").grid(row=2, column=0, sticky="w")
        self.phone_entry = ttk.Entry(form_frame)
        self.phone_entry.grid(row=2, column=1, sticky="ew")

        add_button = ttk.Button(form_frame, text="Add Reader", command=self.add_reader)
        add_button.grid(row=3, column=0, columnspan=2, pady=5)

        # Таблица читателей
        self.tree = ttk.Treeview(self, columns=("ID", "Name", "Email", "Phone", "Registration Date"), show="headings")
        for col in self.tree["columns"]:
            self.tree.heading(col, text=col)
        self.tree.pack(padx=10, pady=10, fill="both", expand=True)

        # Кнопка удаления
        button_frame = ttk.Frame(self)
        button_frame.pack(padx=10, pady=5)
        ttk.Button(button_frame, text="Delete", command=self.delete_selected).pack(side="left", padx=5)

    def refresh_readers(self) -> None:
        for i in self.tree.get_children():
            self.tree.delete(i)
        readers = self.reader_controller.get_all_readers()
        for reader in readers:
            self.tree.insert("", "end", values=(reader.id, reader.name, reader.email, reader.phone, reader.registration_date))

    def add_reader(self) -> None:
        try:
            name = self.name_entry.get()
            email = self.email_entry.get()
            phone = self.phone_entry.get()
            self.reader_controller.add_reader(name, email, phone)
            self.refresh_readers()
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def delete_selected(self) -> None:
        selected = self.tree.selection()
        if not selected:
            return
        for item in selected:
            reader_id = self.tree.item(item)["values"][0]
            self.reader_controller.delete_reader(reader_id)
        self.refresh_readers()
