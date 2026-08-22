contact = {}

# Add Contact
def add_contact(name, number):
    contact[name] = number
    print("Contact added successfully!")

# Update Contact
def update_contact(name, number):
    if name in contact:
        contact[name] = number
        print("Contact updated successfully!")
    else:
        print("Contact not found!")

# Delete Contact
def delete_contact(name):
    if name in contact:
        del contact[name]
        print("Contact deleted successfully!")
    else:
        print("Contact not found!")

# Search Contact
def search_contact(name):
    if name in contact:
        print(f"{name}: {contact[name]}")
    else:
        print("Given contact not found!")

# View All Contacts
def view_all_contact():
    if contact:
        for name, number in contact.items():
            print(f"{name}: {number}")
    else:
        print("No contacts found!")

# Main Menu
def main():
    while True:
        print("\n===== Contact Book =====")
        print("1. Add Contact")
        print("2. Update Contact")
        print("3. Delete Contact")
        print("4. Search Contact")
        print("5. View All Contacts")
        print("6. Exit")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            name = input("Enter name: ")
            number = input("Enter contact number: ")
            add_contact(name, number)

        elif choice == 2:
            name = input("Enter name: ")
            number = input("Enter new number: ")
            update_contact(name, number)

        elif choice == 3:
            name = input("Enter name: ")
            delete_contact(name)

        elif choice == 4:
            name = input("Enter name: ")
            search_contact(name)

        elif choice == 5:
            view_all_contact()

        elif choice == 6:
            print("Program Closed!")
            break

        else:
            print("Invalid choice!")

main()