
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

    # Updates the existing contact with the provided details.
    def update_details(self, details):
        for key, value in details.items():
            setattr(self, key, value)
