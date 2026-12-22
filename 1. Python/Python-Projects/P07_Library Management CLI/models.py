

class Book:

    def __init__(self, isbn, title, author, year, is_available):
        self.isbn = isbn
        self.title = title
        self.author = author
        self.year = year
        self.is_available = is_available


    def __str__(self):
        status = "avaliable" if self.is_available else "borrowed"
        return f"{self.title} by {self.author} ({self.year}) - {status}"

    def to_dict(self):
        return {
            "isbn": self.isbn,
            "title": self.title,
            "author": self.author,
            "year": self.year,
            "is_available": self.is_available
        }

    
    def from_dict():
        pass
