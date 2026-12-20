from book import Book
from member import Member
from library import Library

from custom_exceptions import (
    BookNotAvailableError,
    BookAlreadyIssuedError,
    MemberNotFoundError,
    InvalidBookIDError,
    InvalidMemberIDError,
    BookNotIssuedError
)


library = Library()


def main():

    while True:

        print("\n================================")
        print("     LIBRARY MANAGEMENT SYSTEM")
        print("================================")
        print("1. Add New Book")
        print("2. Display All Books")
        print("3. Search Book")
        print("4. Register Library Member")
        print("5. Display All Members")
        print("6. Issue Book")
        print("7. Return Book")
        print("8. Check Book Availability")
        print("9. Exit")

        try:

            choice = int(input("\nEnter your choice: "))

            if choice == 1:

                book_id = int(input("Enter Book ID: "))
                title = input("Enter Book Title: ").strip()
                author = input("Enter Author Name: ").strip()
                quantity = int(input("Enter Quantity: "))

                if not title or not author or quantity <= 0:
                    raise ValueError("Enter valid book details!")

                book = Book(book_id, title, author, quantity)
                library.add_book(book)

            elif choice == 2:

                library.display_books()

            elif choice == 3:

                book_id = int(input("Enter Book ID: "))
                library.search_book(book_id)

            elif choice == 4:

                member_id = int(input("Enter Member ID: "))
                name = input("Enter Member Name: ").strip()
                email = input("Enter Email: ").strip()
                phone = input("Enter Phone Number: ").strip()

                if not name or not email or not phone:
                    raise ValueError("Member details cannot be empty!")

                member = Member(member_id, name, email, phone)
                library.register_member(member)

            elif choice == 5:

                library.display_members()

            elif choice == 6:

                book_id = int(input("Enter Book ID: "))
                member_id = int(input("Enter Member ID: "))

                library.issue_book(book_id, member_id)

            elif choice == 7:

                book_id = int(input("Enter Book ID: "))
                member_id = int(input("Enter Member ID: "))

                library.return_book(book_id, member_id)

            elif choice == 8:

                book_id = int(input("Enter Book ID: "))
                library.check_availability(book_id)

            elif choice == 9:

                print("Thank you for using Library Management System!")
                break

            else:

                print("Invalid menu choice! Please try again.")

        except ValueError as e:
            print("Input Error:", e)

        except InvalidBookIDError as e:
            print("Book Error:", e)

        except InvalidMemberIDError as e:
            print("Member Error:", e)

        except MemberNotFoundError as e:
            print("Member Error:", e)

        except BookNotAvailableError as e:
            print("Availability Error:", e)

        except BookAlreadyIssuedError as e:
            print("Issue Error:", e)

        except BookNotIssuedError as e:
            print("Return Error:", e)


if __name__ == "__main__":
    main()