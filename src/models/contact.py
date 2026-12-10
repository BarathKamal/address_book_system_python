
"""
Contact Model

Represents an individual person in the Address Book.
Stores personal information including name, address,
location, phone number, and email.
"""


class Contact:

    # Initializes a contact with the provided personal details.
    def __init__(self, first_name, last_name, address,
                 city, state, zip_code, phone, email):

        self.first_name = first_name
        self.last_name = last_name
        self.address = address
        self.city = city
        self.state = state
        self.zip_code = zip_code
        self.phone = phone
        self.email = email

    # Compare two contacts using their first and last names.
    def __eq__(self, other):
        if not isinstance(other, Contact):
            return False

        return (
            self.first_name.lower() == other.first_name.lower()
            and self.last_name.lower() == other.last_name.lower()
        )

    # Updates the existing contact with the provided details.
    def update_details(self, details):
        for key, value in details.items():
            setattr(self, key, value)

    # Formats the contact's details for readable console output.
    def __str__(self):
        return (
            f"{self.first_name} {self.last_name}\n"
            f"Address: {self.address}, {self.city}, {self.state} {self.zip_code}\n"
            f"Phone: {self.phone}\nEmail: {self.email}"
        )
