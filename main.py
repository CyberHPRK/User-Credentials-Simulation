from user_class import login_username, login_pwd, check_login_credentials, User, load_from_db
from access import change_username, change_pwd, print_choice, delete_user

print("\n=================================================")
print("                   User Login                    ")
print("=================================================", end="\n\n")

# Login
while True:
    name_login = login_username()
    pwd_login = login_pwd()
    user_login = User(name_login, pwd_login)
    if (not check_login_credentials(user_login)):
        continue
    break

user = load_from_db()

while True: 
    print_choice()
    choice = int(input("Enter your choice: "))
    match choice:
        # Change username
        case 1:
            user = change_username()
        # Change password
        case 2:
            user = change_pwd()
        # View profile
        case 3:
            print(f"\nUsername: {user.name}")
            print(f"Password: {user.pwd}", end="\n\n")
        # Delete user
        case 4:
            # Safety mechanism
            choice_delete = input("\nAre you sure you want to delete your user?(y/N): ")
            if choice_delete == "Y" or choice_delete == 'y':
                del user
                delete_user()
                print("\nUser deleted")
                break
            else:
                print("\nUser not deleted", end="\n\n")
        # Exit
        case 5:
            break
        case _:
            print("Invalid choice", end="\n\n")

print("\nSession Ended\n")