
"""
AddressBookMain

Entry point of the Address Book System.
Handles console interactions and coordinates
contact operations with the AddressBook model.
"""

from models.contact import Contact
from models.address_book_system import AddressBookSystem
from services.address_book_service import AddressBookService
from services.address_book_system_service import AddressBookSystemService
from services.contact_service import ContactService
from utils.input_validator import (
    is_non_empty,
    normalize_search_type,
    normalize_sort_field,
)


class AddressBookMain:

    # Collects contact details from the console.
    @staticmethod
    def collect_contact_details(existing_contact=None):

        fields = [
            ("first_name", "First name"),
            ("last_name", "Last name"),
            ("address", "Address"),
            ("city", "City"),
            ("state", "State"),
            ("zip_code", "ZIP code"),
            ("phone", "Phone number"),
            ("email", "Email")
        ]

        details = {}

        for attribute, label in fields:

            if existing_contact is None:
                details[attribute] = input(f"Enter {label}: ").strip()

            else:
                current_value = getattr(existing_contact, attribute)
                value = input(f"Enter {label} [{current_value}]: ").strip()

                details[attribute] = value if value else current_value

        return details
   
    # Continuously adds contacts to the address book until the user stops.
    @staticmethod
    def add_contact(address_book, address_book_service):

        while True:

            print("\n----- Add New Contact -----")

            details = AddressBookMain.collect_contact_details()

            contact = Contact(**details)

            if address_book_service.add_contact(address_book, contact):
                print("Contact added successfully!")
            else:
                print("Duplicate contact! This person already exists.")

            choice = input(
                "\nDo you want to add another contact? (yes/no): "
            ).strip().lower()

            if choice not in ("yes", "y"):
                break


    # Searches and edits an existing contact.
    @staticmethod
    def edit_contact(address_book, address_book_service):

        first_name = input("Enter first name to search: ").strip()
        last_name = input("Enter last name to search: ").strip()

        contact = address_book_service.find_contact(address_book, first_name, last_name)

        if contact is None:
            print("Contact not found!")
            return

        print("\nContact found! Enter updated details.")
        print("Press Enter to retain the existing value.\n")

        details = AddressBookMain.collect_contact_details(contact)

        if address_book_service.edit_contact(address_book, first_name, last_name, details):
            print("Contact updated successfully!")

    # Searches and deletes an existing contact.
    @staticmethod
    def delete_contact(address_book, address_book_service):

        first_name = input("Enter first name to delete: ").strip()
        last_name = input("Enter last name to delete: ").strip()

        if address_book_service.delete_contact(address_book, first_name, last_name):
            print("Contact deleted successfully!")
        else:
            print("Contact not found!")


    # Creates a new address book using a name entered by the user.
    @staticmethod
    def create_address_book(system_service):

        name = input("Enter address book name: ").strip()

        if not is_non_empty(name):
            print("Address book name cannot be empty!")
            return

        if system_service.add_address_book(name):
            print(f"Address book '{name}' created successfully!")
        else:
            print("Address book already exists!")

    # Displays all available address books.
    @staticmethod
    def display_address_books(system_service):

        names = system_service.get_address_book_names()

        if not names:
            print("No address books available!")
            return

        print("\n----- Available Address Books -----")

        for index, name in enumerate(names, start=1):
            print(f"{index}. {name}")

    # Retrieves an address book selected by the user.
    @staticmethod
    def select_address_book(system_service):

        AddressBookMain.display_address_books(system_service)

        name = input("\nEnter address book name: ").strip()

        address_book = system_service.get_address_book(name)

        if address_book is None:
            print("Address book not found!")
            return None

        return address_book

    # Search contacts across all address books by city or state.
    @staticmethod
    def search_contacts(address_book_service):
        search_type = normalize_search_type(input("Search by (city/state): "))

        if search_type is None:
            print("Invalid search type.")
            return

        search_value = input(f"Enter {search_type}: ").strip()

        results = address_book_service.search_contacts(
            search_type, search_value
        )

        if not results:
            print("No matching contacts found.")
            return

        for book_name, contact in results:
            print(f"\nAddress Book: {book_name}")
            print(contact)

    # Prompts for a city or state and displays each location's contact count.
    @staticmethod
    def display_contact_counts(address_book_service):
        search_type = normalize_search_type(
            input("Count contacts by (city/state): ")
        )

        if search_type is None:
            print("Invalid search type.")
            return

        counts = address_book_service.count_contacts_by_location(search_type)

        if not counts:
            print(f"No contacts found with a {search_type}.")
            return

        print(f"\n----- Contact Counts by {search_type.title()} -----")

        for location, count in sorted(
            counts.items(), key=lambda item: item[0].casefold()
        ):
            print(f"{location}: {count}")

    # Sorts and displays the contacts in the selected address book.
    @staticmethod
    def sort_contacts_by_name(address_book, address_book_service):
        contacts = address_book_service.sort_contacts_by_name(address_book)

        if not contacts:
            print("This address book has no contacts.")
            return

        print(f"\n----- Contacts in {address_book.name}, Sorted by Name -----")

        for contact in contacts:
            print(contact)

    # Prompts for a location field and displays contacts sorted by that field.
    @staticmethod
    def sort_contacts_by_location(address_book, address_book_service):
        sort_by = normalize_sort_field(input("Sort by (city/state/zip): "))

        if sort_by is None:
            print("Invalid sort field.")
            return

        contacts = address_book_service.sort_contacts_by_location(
            address_book, sort_by
        )

        if not contacts:
            print("This address book has no contacts.")
            return

        sort_label = "ZIP" if sort_by == "zip" else sort_by.title()
        print(
            f"\n----- Contacts in {address_book.name}, "
            f"Sorted by {sort_label} -----"
        )

        for contact in contacts:
            print(contact)
    
    # Displays the application menu and manages multiple address books.
    @staticmethod
    def main():

        print("Welcome to Address Book System!")

        system = AddressBookSystem()
        system_service = AddressBookSystemService(system)
        contact_service = ContactService()
        address_book_service = AddressBookService(system, contact_service)

        while True:

            print("\n===== ADDRESS BOOK SYSTEM =====")
            print("1. Create Address Book")
            print("2. Add Contact")
            print("3. Edit Contact")
            print("4. Delete Contact")
            print("5. Display Address Books")
            print("6. Search Contacts by City/State")
            print("7. Count Contacts by City/State")
            print("8. Sort Contacts by Name")
            print("9. Sort Contacts by City/State/ZIP")
            print("10. Exit")

            choice = input("Enter your choice: ").strip()

            if choice == "1":
                AddressBookMain.create_address_book(system_service)

            elif choice == "2":
                address_book = AddressBookMain.select_address_book(system_service)

                if address_book:
                    AddressBookMain.add_contact(address_book, address_book_service)

            elif choice == "3":
                address_book = AddressBookMain.select_address_book(system_service)

                if address_book:
                    AddressBookMain.edit_contact(address_book, address_book_service)

            elif choice == "4":
                address_book = AddressBookMain.select_address_book(system_service)

                if address_book:
                    AddressBookMain.delete_contact(address_book, address_book_service)

            elif choice == "5":
                AddressBookMain.display_address_books(system_service)

            elif choice == "6":
                AddressBookMain.search_contacts(address_book_service)

            elif choice == "7":
                AddressBookMain.display_contact_counts(address_book_service)

            elif choice == "8":
                address_book = AddressBookMain.select_address_book(system_service)

                if address_book:
                    AddressBookMain.sort_contacts_by_name(
                        address_book, address_book_service
                    )

            elif choice == "9":
                address_book = AddressBookMain.select_address_book(system_service)

                if address_book:
                    AddressBookMain.sort_contacts_by_location(
                        address_book, address_book_service
                    )

            elif choice == "10":
                print("Exiting Address Book System...")
                break

            else:
                print("Invalid choice! Try again.")


if __name__ == "__main__":
    AddressBookMain.main()
