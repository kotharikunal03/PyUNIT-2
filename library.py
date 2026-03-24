class Library:
    def __init__(self, name, author):
        self.name = name
        self.author = author
        self.available = True

    def checkout(self):
        if self.available:
            self.available = False

    def return_book(self):
        self.available = True