
"""
AddressBookMain

Entry point of the Address Book System.
Handles console interactions and coordinates
contact operations with the AddressBook model.
"""

from models.contact import Contact
from models.address_book import AddressBook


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

    # Adds a new contact to the address book.
   
    # Continuously adds contacts to the address book until the user stops.
    @staticmethod
    def add_contact(address_book):

        while True:

            print("\n----- Add New Contact -----")

            details = AddressBookMain.collect_contact_details()

            contact = Contact(**details)

            address_book.add_contact(contact)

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

    # Displays the application menu and handles user selections.
    @staticmethod
    def main():

        print("Welcome to Address Book System!")

        address_book = AddressBook("Personal")

        while True:

            print("\n----- Address Book Menu -----")
            print("1. Add Contact")
            print("2. Edit Contact")
            print("3. Delete Contact")
            print("4. Exit")

            choice = input("Enter your choice: ").strip()

            if choice == "1":
                AddressBookMain.add_contact(address_book)

            elif choice == "2":
                AddressBookMain.edit_contact(address_book)

            elif choice == "3":
                AddressBookMain.delete_contact(address_book)

            elif choice == "4":
                print("Exiting Address Book System...")
                break

            else:
                print("Invalid choice! Try again.")

if __name__ == "__main__":
    AddressBookMain.main()
