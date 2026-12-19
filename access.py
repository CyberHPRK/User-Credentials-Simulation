from user_class import change_db, User, load_from_db
from pathlib import Path

def change_username() -> User:
    # Input username
    while True:
        name_input = input("\nEnter your new username: ")
        # Check username
        if not name_input:
            print("Please enter a valid username")
            continue
        break
    # Retrieve the current user credentials
    user = load_from_db()
    user.name = name_input
    # Update the database
    change_db(user)
    print("Username changed", end="\n\n")
    return user

def change_pwd() -> User:
    # Input password
    while True:
        pwd_input = input("\nEnter your new password: ")
        if not pwd_input:
            print("Please enter your new password")
            continue
        break
    # Check password
    while True:
        # Input nothing
        pwd_check = input("Enter your new password again: ")
        if not pwd_check:
            print("Please re-enter your new password")
            continue
        # Password doublechecking
        if pwd_check != pwd_input:
            print("Wrong password, please re-enter your password")
            continue
        break
    # Retrieve the current user credentials
    user = load_from_db()
    user.pwd = pwd_input
    # Update the database
    change_db(user)
    print("Password changed", end="\n\n")
    return user

def delete_user():
    # Access the current python file
    BASE_DIR = Path(__file__).resolve().parent
    # Access the database
    db_path = BASE_DIR / "database.txt"
    db_path.write_text("", encoding="utf-8")

def print_choice():
    print("=========================================================")
    print("                          Menu                           ")
    print("=========================================================", end="\n\n")
    choice = ("Change username", "Change password", "View profile", "Delete user", "Exit")
    for i in range(5):
        print(f"{i + 1}. {choice[i]}")
    print(" ")