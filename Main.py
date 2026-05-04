from task_1_class import Record, AddressBook
import pickle


def input_error(func):
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)

        except ValueError as e:
            return "Bad arguments for the command" if not str(e) or "not enough values" in str(e) else str(e)
        except IndexError:
            return "Enter a name please."
        except KeyError:
            return "Contact not found"
        except AttributeError:
            return "Such contact or data doesn't exist"

    return inner


def save_data(book, filename="addressbook.pkl"):
    with open(filename, "wb") as f:
        pickle.dump(book, f)


def load_data(filename="addressbook.pkl"):
    try:
        with open(filename, "rb") as f:
            return pickle.load(f)
    except FileNotFoundError:
        return AddressBook()  # Повернення нової адресної книги, якщо файл не знайдено


@input_error
def parse_input(user_input):
    """Normalize input into command and positional arguments."""
    cmd, *args = user_input.split()
    cmd = cmd.strip().lower()
    return cmd, *args


@input_error
def add_contact(args, book: AddressBook):
    """Adds new contact with phone number to address book"""
    name, phone, *_ = args
    name = name.lower()
    record = book.find(name)
    message = "Contact updated."
    if record is None:
        record = Record(name)
        book.add_record(record)
        message = "Contact added."
    if phone:
        record.add_phone(phone)
    return message


@input_error
def change_contact(args, book: AddressBook):
    """changes contact existing phone number to a new one"""
    name, old_phone, new_phone, *_ = args
    name = name.lower()
    record = book.find(name)
    record.edit_phone(old_phone, new_phone)
    return "Contact updated."


@input_error
def show_all(book: AddressBook):
    """Display all contacts or a specific message when phonebook is empty."""
    return str(book) if book.data else "Phonebook is empty, save some contacts first"


@input_error
def show_phone(args, book: AddressBook):
    """Retrieve the phone number for a specific contact."""
    name, *_ = args
    name = name.lower()
    record = book.find(name)
    return "; ".join(p.value for p in record.phones)


@input_error
def add_birthday(args, book: AddressBook):
    """Adds a birthday date to the contact in address book"""
    name, birthday_date, *_ = args
    name = name.lower()
    record = book.find(name)
    record.add_birthday(birthday_date)
    return "Birthday added."


@input_error
def show_birthday(args, book: AddressBook):
    """Shows contact's birthdat date"""
    name, *_ = args
    name = name.lower()
    record = book.find(name)
    return record.birthday.value


@input_error
def birthdays(book: AddressBook):
    """Returns list of contacts with birthday in the next 7 days.
    If birthday comes on weekends, shows date of the next workday."""
    weekly_list = book.get_upcoming_birthdays()
    return "\n".join(f"{item['name']}: {item['birthday']}" for item in weekly_list)


def main():
    book = load_data()
    print("Welcome to the assistant bot!")

    while True:
        user_input = input("Enter a command: ")
        command, *args = parse_input(user_input)

        if command in ["close", "exit"]:
            save_data(book)
            print("Good bye!")
            break

        elif command == "hello":
            print("Hello, how can I help you?")

        elif command == "add":
            print(add_contact(args, book))

        elif command == "change":
            print(change_contact(args, book))

        elif command == "phone":
            print(show_phone(args, book))

        elif command == "all":
            print(show_all(book))

        elif command == "add-birthday":
            print(add_birthday(args, book))

        elif command == "show-birthday":
            print(show_birthday(args, book))

        elif command == "birthdays":
            print(birthdays(book))

        else:
            print("Invalid command.")


if __name__ == "__main__":
    main()
