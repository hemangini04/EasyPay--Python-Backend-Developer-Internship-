class Member:

    def __init__(self, member_id, name, email, phone):

        self.member_id = member_id
        self.name = name
        self.email = email
        self.phone = phone
        self.issued_books = []

    def display_details(self):

        print("\n----- MEMBER DETAILS -----")
        print("Member ID:", self.member_id)
        print("Member Name:", self.name)
        print("Email:", self.email)
        print("Phone:", self.phone)
        print("Issued Books:", self.issued_books)

    def issue_book(self, book_id):

        self.issued_books.append(book_id)

    def return_book(self, book_id):

        if book_id in self.issued_books:
            self.issued_books.remove(book_id)