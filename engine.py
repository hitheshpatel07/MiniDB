from table import Table

class Database:
    def create_table(self, name, columns):
        table = Table(name)
        table.create(columns)
        print(f"Table '{name}' created.")

    def insert(self, name, values):
        table = Table(name)
        table.insert(values)
        print("Row inserted.")

    def select(self, name):
        table = Table(name)
        table.select_all()
