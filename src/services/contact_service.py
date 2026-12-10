"""Operations that update an individual contact."""


class ContactService:
    # Applies updated field values to a contact.
    def update_details(self, contact, details):
        contact.update_details(details)
