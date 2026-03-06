from collections import UserDict
from datetime import datetime, date, timedelta
from typing import Optional, List


class Field:
    """
    Base class for record fields.

    Stores a single value and provides a string representation.
    """

    def __init__(self, value: str) -> None:
        self.value: str = value

    def __str__(self) -> str:
        return str(self.value)


class Name(Field):
    """
    Contact name field (required).

    Currently inherits behavior from Field without extra validation
    """

    pass


class Phone(Field):
    """Phone number field"""

    def __init__(self, value: str) -> None:
        self._validate(value)
        super().__init__(value)

    @staticmethod
    def _validate(value: str) -> None:
        """Validate that the phone number contains exactly 10 digits"""
        if not (isinstance(value, str) and value.isdigit() and len(value) == 10):
            raise ValueError("Phone number must contain exactly 10 digits.")


class Birthday(Field):
    """Birthday field — stores a date parsed from DD.MM.YYYY string"""

    def __init__(self, value: str) -> None:
        try:
            self.value = datetime.strptime(value, "%d.%m.%Y").date()
        except ValueError:
            raise ValueError("Invalid date format. Use DD.MM.YYYY")

    def __str__(self) -> str:
        return self.value.strftime("%d.%m.%Y")


class Record:
    """A contact record that stores a name, a list of phone numbers and an optional birthday"""

    def __init__(self, name: str) -> None:
        self.name: Name = Name(name)
        self.phones: List[Phone] = []
        self.birthday: Optional[Birthday] = None

    def add_phone(self, phone: str) -> None:
        """Add a phone number to the record"""
        self.phones.append(Phone(phone))

    def remove_phone(self, phone: str) -> None:
        """Remove a phone number from the record (first match)"""
        for i, p in enumerate(self.phones):
            if p.value == phone:
                del self.phones[i]
                return

    def edit_phone(self, old_phone: str, new_phone: str) -> None:
        """Replace an existing phone number with a new one"""
        for i, p in enumerate(self.phones):
            if p.value == old_phone:
                self.phones[i] = Phone(new_phone)
                return
        raise ValueError(f"Phone '{old_phone}' not found.")

    def find_phone(self, phone: str) -> Optional[Phone]:
        """Find a phone number in the record"""
        for p in self.phones:
            if p.value == phone:
                return p
        return None

    def add_birthday(self, date_str: str) -> None:
        """Set the birthday for this contact"""
        self.birthday = Birthday(date_str)

    def __str__(self) -> str:
        phones_str = "; ".join(p.value for p in self.phones)
        birthday_str = f", birthday: {self.birthday}" if self.birthday else ""
        return f"Contact name: {self.name.value}, phones: {phones_str}{birthday_str}"


class AddressBook(UserDict):
    """Address book storage for contact records"""

    def add_record(self, record: Record) -> None:
        """Add a Record to the address book"""
        self.data[record.name.value] = record

    def find(self, name: str) -> Optional[Record]:
        """Find a record by contact name"""
        return self.data.get(name)

    def delete(self, name: str) -> None:
        """Delete a record by contact name"""
        self.data.pop(name, None)

    def get_upcoming_birthdays(self) -> list:
        """Return contacts whose birthdays fall within the next 7 days.

        Weekend birthdays are shifted to the following Monday.
        """
        today = date.today()
        result = []

        for record in self.data.values():
            if record.birthday is None:
                continue

            birthday = record.birthday.value

            try:
                birthday_this_year = birthday.replace(year=today.year)
            except ValueError:
                birthday_this_year = date(today.year, 3, 1)

            if birthday_this_year < today:
                try:
                    birthday_this_year = birthday.replace(year=today.year + 1)
                except ValueError:
                    birthday_this_year = date(today.year + 1, 3, 1)

            days_until = (birthday_this_year - today).days

            if 0 <= days_until <= 6:
                weekday = birthday_this_year.weekday()
                if weekday == 5:  # Saturday
                    congratulation_date = birthday_this_year + timedelta(days=2)
                elif weekday == 6:  # Sunday
                    congratulation_date = birthday_this_year + timedelta(days=1)
                else:
                    congratulation_date = birthday_this_year

                result.append(
                    {
                        "name": record.name.value,
                        "congratulation_date": congratulation_date.strftime("%d.%m.%Y"),
                    }
                )

        return result
