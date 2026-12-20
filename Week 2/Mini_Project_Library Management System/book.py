class Book:

    def __init__(self, book_id, title, author, quantity):

        self.book_id = book_id
        self.title = title
        self.author = author
        self.quantity = quantity
        self.available_quantity = quantity

    def display_details(self):

        print("\n----- BOOK DETAILS -----")
        print("Book ID:", self.book_id)
        print("Book Title:", self.title)
        print("Author:", self.author)
        print("Total Quantity:", self.quantity)
        print("Available Quantity:", self.available_quantity)

    def update_availability(self, quantity):

        self.available_quantity += quantity