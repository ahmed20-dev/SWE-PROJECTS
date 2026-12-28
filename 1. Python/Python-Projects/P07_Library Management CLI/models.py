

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

    def __init__(self, member_id, name, borrowed_isbns=None):
        self.member_id = member_id
        self.name = name
        self.borrowed_isbns = [] if borrowed_isbns is None else borrowed_isbns

    def __str__(self):
        return f"Member ID: {self.member_id}, Name: {self.name}, Borrowed Books: {self.borrowed_isbns}"

    def to_dict(self):
        return {
            "member_type": self.member_type,
            "member_id": self.member_id,
            "name": self.name,
            "borrowed_isbns": self.borrowed_isbns
        }

    @classmethod
    def from_dict(cls, data):

        member_type = data.get("member_type")

        data = data.copy()
        data.pop("member_type", None)

        if member_type == "student":
            return StudentMember(**data)

        elif member_type == "teacher":
            return TeacherMember(**data)

        else:
            raise ValueError("Unknown member type")


class StudentMember(Member):
    member_type = "student"

    @property
    def max_books(self):
        return 3


class TeacherMember(Member):
    member_type = "teacher"

    @property
    def max_books(self):
        return 5

student = StudentMember(101, "Ahmed", ["ISBN001", "ISBN002"])
teacher = TeacherMember(102, "Ali", ["ISBN003"])

# Convert objects into dictionaries
student_data = student.to_dict()
teacher_data = teacher.to_dict()

# Recreate objects
new_student = Member.from_dict(student_data)
new_teacher = Member.from_dict(teacher_data)

# Test types
print(type(new_student).__name__)
print(type(new_teacher).__name__)

# Test borrowing limits
print(new_student.max_books)
print(new_teacher.max_books)

# Test data
print(new_student)
print(new_teacher)