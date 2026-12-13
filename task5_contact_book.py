"""
Task 5: Contact Book
Store, view, search, update, and delete contacts.
Contacts are saved to a JSON file so they persist between runs.
"""

import json
import os

DATA_FILE = "contacts.json"
FIELDS = ["name", "phone", "email", "address"]


def load_contacts():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_contacts(contacts):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(contacts, f, indent=2)


def print_contact(contact):
    print("-" * 40)
    for field in FIELDS:
        print(f"  {field.capitalize():<8}: {contact[field] or '-'}")
    print("-" * 40)


def add_contact(contacts):
    print("\n--- Add Contact ---")
    name = input("Name: ").strip()
    if not name:
        print("A name is required. Contact not added.")
        return

    contact = {
        "name": name,
        "phone": input("Phone: ").strip(),
        "email": input("Email: ").strip(),
        "address": input("Address: ").strip(),
    }
    contacts.append(contact)
    save_contacts(contacts)
    print(f"Contact '{name}' added.")


def view_contacts(contacts):
    if not contacts:
        print("\nNo contacts saved yet.")
        return
    print(f"\n{'NAME':<25}{'PHONE'}")
    print("-" * 40)
    for contact in sorted(contacts, key=lambda c: c["name"].lower()):
        print(f"{contact['name']:<25}{contact['phone']}")


def find_matches(contacts, query):
    """Return contacts whose name or phone contains the query (case-insensitive)."""
    query = query.lower()
    return [
        c for c in contacts
        if query in c["name"].lower() or query in c["phone"].lower()
    ]


def search_contacts(contacts):
    query = input("\nSearch by name or phone number: ").strip()
    if not query:
        print("Please enter something to search for.")
        return
    matches = find_matches(contacts, query)
    if not matches:
        print("No matching contacts found.")
        return
    for contact in matches:
        print_contact(contact)


def pick_contact(contacts, action):
    """Find one contact by name or phone. If several match, let the user choose."""
    query = input(f"\nEnter the name or phone number of the contact to {action}: ").strip()
    if not query:
        print("Search cancelled.")
        return None

    matches = find_matches(contacts, query)
    if not matches:
        print("No matching contacts found.")
        return None
    if len(matches) == 1:
        return matches[0]

    print("Multiple contacts matched:")
    for number, contact in enumerate(matches, start=1):
        print(f"  {number}. {contact['name']} ({contact['phone']})")
    try:
        choice = int(input("Select a number: "))
        if 1 <= choice <= len(matches):
            return matches[choice - 1]
    except ValueError:
        pass
    print("Invalid selection.")
    return None


def update_contact(contacts):
    contact = pick_contact(contacts, "update")
    if contact is None:
        return

    print_contact(contact)
    print("Press Enter to keep the current value.")
    for field in FIELDS:
        new_value = input(f"{field.capitalize()} [{contact[field]}]: ").strip()
        if new_value:
            contact[field] = new_value

    save_contacts(contacts)
    print("Contact updated.")


def delete_contact(contacts):
    contact = pick_contact(contacts, "delete")
    if contact is None:
        return

    print_contact(contact)
    confirm = input(f"Are you sure you want to delete '{contact['name']}'? (y/n): ").strip().lower()
    if confirm == "y":
        contacts.remove(contact)
        save_contacts(contacts)
        print("Contact deleted.")
    else:
        print("Deletion cancelled.")


def main():
    contacts = load_contacts()
    menu = (
        "\n============ CONTACT BOOK ============"
        "\n1. Add contact"
        "\n2. View all contacts"
        "\n3. Search contact"
        "\n4. Update contact"
        "\n5. Delete contact"
        "\n6. Exit"
        "\n======================================"
    )

    while True:
        print(menu)
        choice = input("Choose an option (1-6): ").strip()

        if choice == "1":
            add_contact(contacts)
        elif choice == "2":
            view_contacts(contacts)
        elif choice == "3":
            search_contacts(contacts)
        elif choice == "4":
            update_contact(contacts)
        elif choice == "5":
            delete_contact(contacts)
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please choose a number from 1 to 6.")


if __name__ == "__main__":
    main()
