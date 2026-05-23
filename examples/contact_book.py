"""Simple contact book example using dictionaries."""


def add_contact(contacts: dict[str, str], name: str, phone: str) -> None:
    """Add or update a contact."""
    contacts[name] = phone


def find_contact(contacts: dict[str, str], name: str) -> str:
    """Find a contact by name."""
    return contacts.get(name, "Contact not found")


def main() -> None:
    """Run a small contact book demo."""
    contacts: dict[str, str] = {}

    add_contact(contacts, "Kamran", "9876543210")
    add_contact(contacts, "AI Mentor", "9000000000")

    print("Contact Book")
    print("------------")
    print("All contacts:", contacts)
    print("Kamran:", find_contact(contacts, "Kamran"))
    print("Unknown:", find_contact(contacts, "Unknown"))


if __name__ == "__main__":
    main()
