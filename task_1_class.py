from collections import UserDict
from datetime import datetime, date, timedelta

class InvalidPhoneFormat(Exception):
    pass


class Field:
    """Base class for typed record fields."""

    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)


class Name(Field):
    """Represents a contact name."""

    def __init__(self, value):
        super().__init__(value)


class Phone(Field):
    """Represents a phone number with simple validation."""

    def __init__(self, value):
        if value.isdigit() and len(value) == 10:
            super().__init__(value)
        else:
            raise ValueError("Please provide a valid 10 digits phone")


class Birthday(Field):
    def __init__(self, value):
        try:
            datetime.strptime(value, '%d.%m.%Y')
            super().__init__(value)
        except ValueError:
            raise ValueError("Invalid date format. Use DD.MM.YYYY")


class Record:
    """Stores a contact's name and associated phone numbers."""

    def __init__(self, name):
        self.name = Name(name)
        self.phones = []
        self.birthday = None

    def find_phone(self, phone: str): # Return the matching Phone object or None if not present.
        for p in self.phones:
            if p.value == phone:
                return p
        return None

    def add_phone(self, phone: str):
        self.phones.append(Phone(phone)) # Add a validated phone number to the contact.

    def remove_phone(self, phone: str): # Remove a phone number from the contact if it exists.
        phone = self.find_phone(phone)
        if phone:
            self.phones.remove(phone)

    def edit_phone(self, old_phone: str, new_phone: str): # Replace an existing phone number with a new validated one.
        found = False
        for p in self.phones:
            if p.value == old_phone:
                p_index = self.phones.index(p)
                self.phones[p_index] = Phone(new_phone)
                found = True
                break
        if not found:
            raise ValueError("Phone not found")

    def add_birthday(self, birthday):
        self.birthday = Birthday(birthday)

    def __str__(self):
        phones_str = '; '.join(p.value for p in self.phones)
        
        if self.birthday:
            return f"Contact name: {self.name.value}, birthday: {self.birthday.value}, phones: {phones_str}"
        return f"Contact name: {self.name.value}, phones: {phones_str}"

class AddressBook(UserDict):
    """Container for multiple contact records."""

    def add_record(self, record): # Add a record in the address book.
        self.data[record.name.value] = record

    def find(self, name): # Retrieve a record by contact name.
        return self.data.get(name)

    def delete(self, name): # Delete a record from the address book if present.
        self.data.pop(name, None)

    def get_upcoming_birthdays(self):
        upcoming_birthdays = []
        today = date.today()

        def find_next_weekday(start_date, weekday):
            days_ahead = weekday - start_date.weekday()
            if days_ahead <= 0:
                days_ahead += 7
            return start_date + timedelta(days=days_ahead)


        def adjust_for_weekend(birthday):
            if birthday.weekday() >= 5:
                return find_next_weekday(birthday, 0)
            return birthday
        
        def date_to_string(date):
            return date.strftime("%d.%m.%Y")

        for user in self.data.values():

            if not user.birthday:
                continue

            birthday_this_year = datetime.strptime(user.birthday.value, "%d.%m.%Y").date().replace(year=today.year)
            
            if birthday_this_year < today:
                birthday_this_year = datetime.strptime(user.birthday.value, "%d.%m.%Y").date().replace(year=today.year + 1)
                

            if 0 <= (birthday_this_year - today).days <= 7:
                
                birthday_this_year = adjust_for_weekend(birthday_this_year)


                congratulation_date_str = date_to_string(birthday_this_year)
                upcoming_birthdays.append({"name": user.name.value, "birthday": congratulation_date_str})
        return upcoming_birthdays

    def __str__(self): # Return a human-readable string for all stored records.
        return "\n".join(str(value) for value in self.data.values())