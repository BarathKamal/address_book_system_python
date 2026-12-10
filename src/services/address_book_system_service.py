"""Business operations for the collection of address books."""

from models.address_book import AddressBook


class AddressBookSystemService:
    # Stores the system model managed by this service.
    def __init__(self, system):
        self.system = system

    # Creates a uniquely named address book.
    def add_address_book(self, name):
        if name in self.system.address_books:
            return False
        self.system.address_books[name] = AddressBook(name)
        return True

    # Retrieves an address book by its name.
    def get_address_book(self, name):
        return self.system.address_books.get(name)

    # Returns the names of all address books.
    def get_address_book_names(self):
        return list(self.system.address_books)
