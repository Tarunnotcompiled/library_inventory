import logging

class Book:
    def __init__(self, title, author, isbn, status="available"):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.status = status

    def issue(self):
        if self.is_available():
            self.status = "issued"
        else:
            logging.info("Book already issued.")

    def return_book(self):
        self.status = "available"

    def is_available(self):
        return self.status == "available"

    def __str__(self):
        return f"{self.title}, {self.author}, {self.isbn}, {self.status}"

    def to_dict(self):
        return vars(self)