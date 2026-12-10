"""Manages contacts in address books and searches across the system."""

class AddressBookService:

    def __init__(self, address_book_system, contact_service):
        self.address_book_system = address_book_system
        self.contact_service = contact_service

    def add_contact(self, address_book, contact):
        if any(existing == contact for existing in address_book.contacts):
            return False
        address_book.contacts.append(contact)
        return True

    def find_contact(self, address_book, first_name, last_name):
        first_name, last_name = first_name.casefold(), last_name.casefold()
        return next((contact for contact in address_book.contacts
                     if contact.first_name.casefold() == first_name
                     and contact.last_name.casefold() == last_name), None)

    def edit_contact(self, address_book, first_name, last_name, details):
        contact = self.find_contact(address_book, first_name, last_name)
        if contact is None:
            return False
        self.contact_service.update_details(contact, details)
        return True

    def delete_contact(self, address_book, first_name, last_name):
        contact = self.find_contact(address_book, first_name, last_name)
        if contact is None:
            return False
        address_book.contacts.remove(contact)
        return True

    # Search contacts across all address books by city or state.
    def search_contacts(self, search_type, search_value):
        results = []

        for book_name, address_book in self.address_book_system.address_books.items():
            for contact in address_book.contacts:
                if search_type == "city":
                    matches = contact.city.lower() == search_value.lower()
                elif search_type == "state":
                    matches = contact.state.lower() == search_value.lower()
                else:
                    return []

                if matches:
                    results.append((book_name, contact))

        return results
