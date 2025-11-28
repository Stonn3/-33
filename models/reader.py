# Здесь должна быть модель Reader согласно README.md

from datetime import datetime
import re

class Reader:
    def __init__(self, name, email, phone) -> None:
        if not name:
            raise ValueError("Имя читателя не может быть пустым")
        if not self._is_valid_email(email):
            raise ValueError("Некорректный email")

        self.id = None
        self.name = name
        self.email = email
        self.phone = phone
        self.registration_date = datetime.now()

    def _is_valid_email(self, email) -> bool:
        # Простая проверка email через регулярку
        pattern = r"[^@]+@[^@]+\.[^@]+"
        return bool(re.match(pattern, email))

    def update_info(self, name=None, email=None, phone=None) -> None:
        if name:
            self.name = name
        if email:
            if not self._is_valid_email(email):
                raise ValueError("Некорректный email")
            self.email = email
        if phone:
            self.phone = phone

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email,
            "phone": self.phone,
            "registration_date": self.registration_date,
        }
