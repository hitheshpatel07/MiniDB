import os
from storage import Storage

class Table:
    def __init__(self, name):
        self.name = name
        self.path = f"data/{name}.db"
        self.storage = Storage(self.path)

    def create(self, columns):
        if os.path.exists(self.path):
            print("Table already exists.")
            return
        self.storage.write_header(columns)

    def insert(self, values):
        self.storage.write_row(values)

    def select_all(self):
        header, rows = self.storage.read_all()
        print("\n | ".join(header))
        print("-" * 40)
        for row in rows:
            print(" | ".join(row))
