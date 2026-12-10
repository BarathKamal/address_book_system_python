
"""
AddressBook Model

Manages a collection of contacts belonging to an
individual address book. Supports adding, searching,
and editing contact information.
"""


class AddressBook:

    # Initializes an address book with an empty contact list.
    def __init__(self, name):
        self.name = name
        self.contacts = []

    # Add a contact only if it does not already exist.
    def add_contact(self, contact):
        if any(existing == contact for existing in self.contacts):
            return False

        self.contacts.append(contact)
        return True

    # Searches for a contact using first name and last name.
    def find_contact(self, first_name, last_name):

        for contact in self.contacts:
            if (contact.first_name.lower() == first_name.lower()
                    and contact.last_name.lower() == last_name.lower()):
                return contact

        return None

    # Updates the details of an existing contact.
    def edit_contact(self, first_name, last_name, details):

        contact = self.find_contact(first_name, last_name)

        if contact is None:
            print("Contact not found!")
            return False

        contact.update_details(details)
        print("Contact updated successfully!")
        return True

    
    # Deletes an existing contact using first name and last name.
    def delete_contact(self, first_name, last_name):

        contact = self.find_contact(first_name, last_name)

        if contact is None:
            print("Contact not found!")
            return False

        self.contacts.remove(contact)

        print("Contact deleted successfully!")
        return True

