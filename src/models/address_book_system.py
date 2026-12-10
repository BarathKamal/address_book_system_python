
"""
AddressBookSystem Model

Manages multiple AddressBook instances using a dictionary.
Each address book is identified by its unique name.
Provides operations to create and retrieve address books.
"""

from models.address_book import AddressBook

class AddressBookSystem:

    # Initializes the system with an empty dictionary of address books.
    def __init__(self):
        self.address_books = {}

    # Creates and adds a new address book if its name is unique.
    def add_address_book(self, name):

        if name in self.address_books:
            print("Address book already exists!")
            return False

        self.address_books[name] = AddressBook(name)
        print(f"Address book '{name}' created successfully!")
        return True

    # Retrieves an address book using its name.
    def get_address_book(self, name):
        return self.address_books.get(name)

    # Returns all address book names maintained by the system.
    def get_address_book_names(self):
        return list(self.address_books.keys())


