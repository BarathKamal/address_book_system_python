class Contact:
    
    """A class to represent a contact in the address book."""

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