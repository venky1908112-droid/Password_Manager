import json
import random
import string
import os

FILE = "passwords.json"

# Load saved passwords
def load_passwords():
    if os.path.exists(FILE):
        with open(FILE, "r") as f:
            return json.load(f)
    return {}

# Save passwords
def save_passwords(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)

# Add password
def add_password():
    site = input("Enter website: ")
    username = input("Enter username: ")
    password = input("Enter password: ")

    data = load_passwords()
    data[site] = {"username": username, "password": password}

    save_passwords(data)
    print("Password saved successfully!")
#delete password
def delete_password():
    site = input("Enter website to delete: ")
    data = load_passwords()

    if site in data:
        del data[site]
        save_passwords(data)
        print("Password deleted successfully!")
    else:
        print("No password found for this website.")

# Retrieve password
def get_password():
    site = input("Enter website: ")
    data = load_passwords()

    if site in data:
        print("Username:", data[site]["username"])
        print("Password:", data[site]["password"])
    else:
        print("No password found.")

# Generate strong password
def generate_password():
    length = 12
    chars = string.ascii_letters + string.digits + "!@#$%^&*"
    password = "".join(random.choice(chars) for _ in range(length))
    print("Generated Password:", password)

# Menu
while True:
    print("\nPassword Manager")
    print("1. Add Password")
    print("2. Get Password")
    print("3. Generate Password")
    print("4. Delete Password")
    print("5. Exit")
    choice = input("Choose option: ")

    if choice == "1":
        add_password()
    elif choice == "2":
        get_password()
    elif choice == "3":
        generate_password()
    elif choice == "4":
        delete_password()
    elif choice == "5":
        break
    else:
        print("Invalid option")