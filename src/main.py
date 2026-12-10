
"""
AddressBookMain

Entry point of the Address Book System.
Handles console interactions and coordinates
contact operations with the AddressBook model.
"""

from models.contact import Contact
from models.address_book import AddressBook
from models.address_book_system import AddressBookSystem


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
    def add_contact(address_book):

        while True:

            print("\n----- Add New Contact -----")

            details = AddressBookMain.collect_contact_details()

            contact = Contact(**details)

            if address_book.add_contact(contact):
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
    def edit_contact(address_book):

        first_name = input("Enter first name to search: ").strip()
        last_name = input("Enter last name to search: ").strip()

        contact = address_book.find_contact(first_name, last_name)

        if contact is None:
            print("Contact not found!")
            return

        print("\nContact found! Enter updated details.")
        print("Press Enter to retain the existing value.\n")

        details = AddressBookMain.collect_contact_details(contact)

        address_book.edit_contact(first_name, last_name, details)

    # Searches and deletes an existing contact.
    @staticmethod
    def delete_contact(address_book):

        first_name = input("Enter first name to delete: ").strip()
        last_name = input("Enter last name to delete: ").strip()

        address_book.delete_contact(first_name, last_name)


    # Creates a new address book using a name entered by the user.
    @staticmethod
    def create_address_book(system):

        name = input("Enter address book name: ").strip()

        if not name:
            print("Address book name cannot be empty!")
            return

        system.add_address_book(name)

    # Displays all available address books.
    @staticmethod
    def display_address_books(system):

        names = system.get_address_book_names()

        if not names:
            print("No address books available!")
            return

        print("\n----- Available Address Books -----")

        for index, name in enumerate(names, start=1):
            print(f"{index}. {name}")

    # Retrieves an address book selected by the user.
    @staticmethod
    def select_address_book(system):

        AddressBookMain.display_address_books(system)

        name = input("\nEnter address book name: ").strip()

        address_book = system.get_address_book(name)

        if address_book is None:
            print("Address book not found!")
            return None

        return address_book

    
    # Displays the application menu and manages multiple address books.
    @staticmethod
    def main():

        print("Welcome to Address Book System!")

        system = AddressBookSystem()

        while True:

            print("\n----- Address Book System -----")
            print("1. Create Address Book")
            print("2. Add Contact")
            print("3. Edit Contact")
            print("4. Delete Contact")
            print("5. Display Address Books")
            print("6. Exit")

            choice = input("Enter your choice: ").strip()

            if choice == "1":
                AddressBookMain.create_address_book(system)

            elif choice == "2":
                address_book = AddressBookMain.select_address_book(system)

                if address_book:
                    AddressBookMain.add_contact(address_book)

            elif choice == "3":
                address_book = AddressBookMain.select_address_book(system)

                if address_book:
                    AddressBookMain.edit_contact(address_book)

            elif choice == "4":
                address_book = AddressBookMain.select_address_book(system)

                if address_book:
                    AddressBookMain.delete_contact(address_book)

            elif choice == "5":
                AddressBookMain.display_address_books(system)

            elif choice == "6":
                print("Exiting Address Book System...")
                break

            else:
                print("Invalid choice! Try again.")


if __name__ == "__main__":
    AddressBookMain.main()
