"""Manages contacts in address books and searches across the system."""

from collections import defaultdict

class AddressBookService:

    # Initializes the city and state indexes from all existing contacts.
    def __init__(self, address_book_system, contact_service):
        self.address_book_system = address_book_system
        self.contact_service = contact_service
        self.city_person_dictionary = defaultdict(list)
        self.state_person_dictionary = defaultdict(list)

        for book_name, address_book in address_book_system.address_books.items():
            for contact in address_book.contacts:
                self._add_to_indexes(book_name, contact)

    # Adds one contact to its city and state indexes.
    def _add_to_indexes(self, book_name, contact):
        city = contact.city.strip().casefold()
        state = contact.state.strip().casefold()
        self.city_person_dictionary[city].append((book_name, contact))
        self.state_person_dictionary[state].append((book_name, contact))

    # Removes a contact from its previous city and state index entries.
    def _remove_from_indexes(self, book_name, contact):
        for index, key in (
            (self.city_person_dictionary, contact.city.strip().casefold()),
            (self.state_person_dictionary, contact.state.strip().casefold()),
        ):
            entries = index.get(key, [])
            remaining = [
                (entry_book, indexed_contact)
                for entry_book, indexed_contact in entries
                if entry_book != book_name or indexed_contact is not contact
            ]
            if remaining:
                index[key] = remaining
            else:
                index.pop(key, None)

    # Adds a contact to a book when its name is not already present there.
    def add_contact(self, address_book, contact):
        if any(existing == contact for existing in address_book.contacts):
            return False
        address_book.contacts.append(contact)
        self._add_to_indexes(address_book.name, contact)
        return True

    # Finds a contact in a book by case-insensitive first and last name.
    def find_contact(self, address_book, first_name, last_name):
        first_name, last_name = first_name.casefold(), last_name.casefold()
        return next((contact for contact in address_book.contacts
                     if contact.first_name.casefold() == first_name
                     and contact.last_name.casefold() == last_name), None)

    # Updates a contact and refreshes its city and state index entries.
    def edit_contact(self, address_book, first_name, last_name, details):
        contact = self.find_contact(address_book, first_name, last_name)
        if contact is None:
            return False
        self._remove_from_indexes(address_book.name, contact)
        self.contact_service.update_details(contact, details)
        self._add_to_indexes(address_book.name, contact)
        return True

    # Deletes a contact from a book and both location indexes.
    def delete_contact(self, address_book, first_name, last_name):
        contact = self.find_contact(address_book, first_name, last_name)
        if contact is None:
            return False
        self._remove_from_indexes(address_book.name, contact)
        address_book.contacts.remove(contact)
        return True

    # Search contacts across all address books by city or state.
    def search_contacts(self, search_type, search_value):
        search_type = search_type.strip().casefold()
        search_value = search_value.strip().casefold()

        if search_type == "city":
            return list(self.city_person_dictionary.get(search_value, []))
        if search_type == "state":
            return list(self.state_person_dictionary.get(search_value, []))
        return []

    # Counts contacts grouped by city or state using the existing location index.
    def count_contacts_by_location(self, search_type):
        search_type = search_type.strip().casefold()

        if search_type == "city":
            location_index = self.city_person_dictionary
            location_attribute = "city"
        elif search_type == "state":
            location_index = self.state_person_dictionary
            location_attribute = "state"
        else:
            return {}

        counts = {}

        for entries in location_index.values():
            if not entries:
                continue

            location = getattr(entries[0][1], location_attribute).strip()
            if location:
                counts[location] = len(entries)

        return counts

    # Sorts an address book's contacts alphabetically by first and last name.
    def sort_contacts_by_name(self, address_book):
        address_book.contacts.sort(
            key=lambda contact: (
                contact.first_name.casefold(),
                contact.last_name.casefold(),
            )
        )
        return address_book.contacts

    # Sorts contacts by city, state, or ZIP, then by each person's name.
    def sort_contacts_by_location(self, address_book, sort_by):
        sort_by = sort_by.strip().casefold()
        sort_attributes = {
            "city": "city",
            "state": "state",
            "zip": "zip_code",
        }
        attribute = sort_attributes.get(sort_by)

        if attribute is None:
            return None

        address_book.contacts.sort(
            key=lambda contact: (
                getattr(contact, attribute).strip().casefold(),
                contact.first_name.casefold(),
                contact.last_name.casefold(),
            )
        )
        return address_book.contacts
