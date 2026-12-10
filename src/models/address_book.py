
"""
AddressBook Model

Stores a collection of contacts belonging to an individual address book.
"""


class AddressBook:

    # Initializes an address book with an empty contact list.
    def __init__(self, name):
        self.name = name
        self.contacts = []

