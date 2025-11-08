class LibraryItem:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year

    def library_details(self):
        return f"{self.title} {self.author} {self.year}'s details"

class Book(LibraryItem):
    pass


class Magazine(LibraryItem):
    def __init__(self, title, author, year, issue_number):
        super().__init__(title, author, year)
        self.issue_number = issue_number

    def Magazine_info(self):
        return f"{self.library_details()} and it's issue number, {self.issue_number}"


Magazine1 = Magazine("Sea Life",  "Joshua", "2009", "17387")
print(Magazine1.Magazine_info())


