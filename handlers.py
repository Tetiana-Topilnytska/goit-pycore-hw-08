from typing import List

from models import AddressBook, Record
from decorators import input_error


@input_error
def add_contact(args: List[str], book: AddressBook) -> str:
    """
    Add a new contact or add a phone to an existing one.

    Expected format:
        add <name> <phone>

    Returns status message.
    """
    name, phone, *_ = args
    record = book.find(name)
    if record is None:
        record = Record(name)
        record.add_phone(phone)
        book.add_record(record)
        return "Contact added."
    record.add_phone(phone)
    return "Phone added to existing contact."


@input_error
def change_contact(args: List[str], book: AddressBook) -> str:
    """
    Change phone number for an existing contact.

    Expected format:
        change <name> <old_phone> <new_phone>
    """
    name, old_phone, new_phone = args
    record = book.find(name)
    if record is None:
        raise KeyError
    record.edit_phone(old_phone, new_phone)
    return "Contact updated."


@input_error
def show_phone(args: List[str], book: AddressBook) -> str:
    """
    Show phone numbers for a given contact.

    Expected format:
        phone <name>
    """
    name: str = args[0]
    record = book.find(name)
    if record is None:
        raise KeyError
    return "; ".join(p.value for p in record.phones)


@input_error
def show_all(args: List[str], book: AddressBook) -> str:
    """Show all saved contacts."""
    if not book.data:
        return "No contacts saved."
    return "\n".join(str(record) for record in book.data.values())


@input_error
def add_birthday(args: List[str], book: AddressBook) -> str:
    """
    Add a birthday to a contact.

    Expected format:
        add-birthday <name> <DD.MM.YYYY>
    """
    name, date_str = args
    record = book.find(name)
    if record is None:
        raise KeyError
    record.add_birthday(date_str)
    return "Birthday added."


@input_error
def show_birthday(args: List[str], book: AddressBook) -> str:
    """
    Show the birthday of a contact.

    Expected format:
        show-birthday <name>
    """
    name: str = args[0]
    record = book.find(name)
    if record is None:
        raise KeyError
    if record.birthday is None:
        return f"{name} has no birthday set."
    return str(record.birthday)


@input_error
def birthdays(args: List[str], book: AddressBook) -> str:
    """Show contacts whose birthdays fall within the next 7 days."""
    upcoming = book.get_upcoming_birthdays()
    if not upcoming:
        return "No upcoming birthdays in the next 7 days."
    return "\n".join(
        f"{entry['name']}: {entry['congratulation_date']}" for entry in upcoming
    )
