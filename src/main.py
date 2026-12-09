from models.contact import Contact
from models.address_book import AddressBook

"""
Entry point for the Address Book System.
"""

class AddressBookMain:

    @staticmethod
    def main():

        print("Welcome to Address Book System!")

        address_book = AddressBook("Personal")

        first_name = input("Enter first name: ")
        last_name = input("Enter last name: ")
        address = input("Enter address: ")
        city = input("Enter city: ")
        state = input("Enter state: ")
        zip_code = input("Enter ZIP code: ")
        phone = input("Enter phone number: ")
        email = input("Enter email: ")

        contact = Contact(
            first_name, last_name, address,
            city, state, zip_code, phone, email
        )

        address_book.add_contact(contact)


if __name__ == "__main__":
    AddressBookMain.main()