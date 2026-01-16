class Book:
    def __init__(self, in_title, in_author, in_year):
        self.title = in_title
        self.author = in_author
        self.year = in_year

    def __eq__(self, other):
        return self.title == other.title and self.author == other.author and self.year == other.year



b = Book("jfej", "bdwb", "1999") # b.__init__()
b1 = Book("jfej", "bdwb", "1999")
print(b == b1) ## b.__eq__(b1)