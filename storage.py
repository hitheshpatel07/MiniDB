class Storage:
    def __init__(self, path):
        self.path = path

    def write_header(self, columns):
        with open(self.path, "w") as f:
            f.write(",".join(columns) + "\n")

    def write_row(self, values):
        with open(self.path, "a") as f:
            f.write(",".join(values) + "\n")

    def read_all(self):
        with open(self.path, "r") as f:
            lines = f.readlines()
        header = lines[0].strip().split(",")
        rows = [line.strip().split(",") for line in lines[1:]]
        return header, rows
