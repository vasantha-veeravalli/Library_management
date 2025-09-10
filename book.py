class Book:
    total_books = 0
    total_issued_books = 0
    def __init__(self,title,author):
        self.title = title
        self.author = author
        self.issued_to = None
        Book.total_books +=1
    def issue(self,borrower_name):
        if self.issued_to is None:
            self.issued_to = borrower_name
            Book.total_issued_books +=1
            return True
        else:
            return False
    def return_book(self):
        if self.issued_to is not None:
            self.issued_to = None
            Book.total_issued_books -=1
            return True
        else:
            return False
    def show_status(self):
        status = f"title: {self.title} ,author: {self.author}"
        status += f"Issued to : {self.issued_to}" if self.issued_to else "Available"
        return status