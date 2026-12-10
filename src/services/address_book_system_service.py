"""Business operations for the collection of address books."""

from models.address_book import AddressBook


class AddressBookSystemService:
    def __init__(self, system):
        self.system = system

    def add_address_book(self, name):
        if name in self.system.address_books:
            return False
        self.system.address_books[name] = AddressBook(name)
        return True

    def get_address_book(self, name):
        return self.system.address_books.get(name)

    def get_address_book_names(self):
        return list(self.system.address_books)
