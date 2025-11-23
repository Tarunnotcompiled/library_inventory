import json, logging
from pathlib import Path
from book import Book

class LibraryInventory:
    def __init__(self, catalog="books.json"):
        self.catalog = catalog
        self.books = []
        try:
            if Path(self.catalog).exists():
                with open(self.catalog) as f:
                    self.books = [Book(**b) for b in json.load(f)]
        except Exception as e:
            logging.error(f"Error loading catalog: {e}")
            self.books = []

    def add_book(self, title, author, isbn):
        self.books.append(Book(title, author, isbn))
        self.save()

    def search_by_title(self, title):
        return [b for b in self.books if b.title == title]

    def search_by_isbn(self, isbn):
        return [b for b in self.books if b.isbn == isbn]

    def display_all(self):
        for b in self.books: print(b)

    def save(self):
        try:
            with open(self.catalog, "w") as f:
                json.dump([b.to_dict() for b in self.books], f)
            logging.info("Catalog saved.")
        except Exception as e:
            logging.error(f"Error saving: {e}")