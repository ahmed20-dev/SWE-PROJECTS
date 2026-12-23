

class Book:

    def __init__(self, isbn, title, author, year, is_available):
        self.isbn = isbn
        self.title = title
        self.author = author
        self.year = year
        self.is_available = is_available


    def __str__(self):
        status = "available" if self.is_available else "borrowed"
        return f"{self.title} by {self.author} ({self.year}) - {status}"

    def to_dict(self):
        return {
            "isbn": self.isbn,
            "title": self.title,
            "author": self.author,
            "year": self.year,
            "is_available": self.is_available
        }

    @classmethod
    def from_dict(cls, data):
        return cls(**data)

class Member:

    def __init__(self, member_id, name, borrowed_isbns ):
        self.member_id = member_id
        self.name = name
        self.borrowed_isbns = borrowed_isbns

        def to_dict(self):
            pass
        def from_dict(self):
            pass


class StudentMember(Member):

    @property
    def max_books(self):
        return 3

class TeacherMember(Member):

    @property
    def max_books(self):
        return 5
    
member = Member(1, "Ahmed", ["123", "456"])


print(member)


