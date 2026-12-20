from book import Book
from member import Member

from custom_exceptions import (
    BookNotAvailableError,
    BookAlreadyIssuedError,
    MemberNotFoundError,
    InvalidBookIDError,
    InvalidMemberIDError,
    BookNotIssuedError
)


class Library:

    def __init__(self):

        self.books = {}
        self.members = {}

    def add_book(self, book):

        if book.book_id in self.books:
            print("Book ID already exists!")
        else:
            self.books[book.book_id] = book
            print("Book added successfully!")

    def display_books(self):

        if not self.books:
            print("No books available!")
            return

        for book in self.books.values():
            book.display_details()

    def search_book(self, book_id):

        if book_id not in self.books:
            raise InvalidBookIDError("Book ID not found!")

        self.books[book_id].display_details()

    def register_member(self, member):

        if member.member_id in self.members:
            print("Member ID already exists!")
        else:
            self.members[member.member_id] = member
            print("Member registered successfully!")

    def display_members(self):

        if not self.members:
            print("No registered members!")
            return

        for member in self.members.values():
            member.display_details()

    def issue_book(self, book_id, member_id):

        if book_id not in self.books:
            raise InvalidBookIDError("Invalid Book ID!")

        if member_id not in self.members:
            raise MemberNotFoundError("Member not registered!")

        book = self.books[book_id]
        member = self.members[member_id]

        if book_id in member.issued_books:
            raise BookAlreadyIssuedError("Book already issued to this member!")

        if book.available_quantity <= 0:
            raise BookNotAvailableError("Book is currently unavailable!")

        book.update_availability(-1)
        member.issue_book(book_id)

        print("Book issued successfully!")

    def return_book(self, book_id, member_id):

        if book_id not in self.books:
            raise InvalidBookIDError("Invalid Book ID!")

        if member_id not in self.members:
            raise MemberNotFoundError("Member not registered!")

        book = self.books[book_id]
        member = self.members[member_id]

        if book_id not in member.issued_books:
            raise BookNotIssuedError("This book was not issued to this member!")

        member.return_book(book_id)
        book.update_availability(1)

        print("Book returned successfully!")

    def check_availability(self, book_id):

        if book_id not in self.books:
            raise InvalidBookIDError("Book ID not found!")

        book = self.books[book_id]

        print("Book Title:", book.title)
        print("Available Copies:", book.available_quantity)