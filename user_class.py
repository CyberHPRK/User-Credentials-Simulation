from pathlib import Path

class User:
    def __init__(self, name: str, pwd: str):
        self.name = name
        self.pwd = pwd

def create_username() -> str:
    # Input username
    while True:
        name_input = input("Create your username: ")
        # Check username
        if not name_input:
            print("Please enter a valid username")
            continue
        break
    return name_input

def create_pwd() -> str:
    # Input password
    while True:
        pwd_input = input("Create your password: ")
        if not pwd_input:
            print("Please enter your password")
            continue
        break
    # Check password
    while True:
        pwd_check = input("Enter your password again: ")
        # Input nothing
        if not pwd_check:
            print("Please re-enter your password")
            continue
        # Password doublechecking
        if pwd_check != pwd_input:
            print("Wrong password, please re-enter your password")
            continue
        break
    return pwd_input

def load_from_db() -> User:
    # Access the file
    BASE_DIR = Path(__file__).resolve().parent
    db_path = BASE_DIR / "database.txt"

    # Access the database
    content = db_path.read_text(encoding="utf-8").strip()
    name_input, pwd_input = content.split(",", 1)

    # Class to check the login credentials
    user_check = User(name_input, pwd_input)
    return user_check

def login_username() -> str:
    # Input username
    while True:
        name_input = input("Enter your username: ")
        # Check username
        if not name_input:
            print("Please enter a valid username")
            continue
        break
    return name_input

def login_pwd() -> str:
    # Input password
    while True:
        pwd_input = input("Enter your password: ")
        # Input nothing
        if not pwd_input:
            print("Please enter your password")
            continue
        break
    return pwd_input

def check_login_credentials(user_login: User) -> bool:
    user_check = load_from_db()
    # Invalidation
    if user_login.name != user_check.name or user_login.pwd != user_check.pwd:
        print("Wrong credentials, access denied")
        return False
    print("Access granted", end="\n\n")
    return True

def change_db(user_new: User):
    path = Path("database.txt")
    with path.open("w", encoding="utf-8") as f:
        f.write(f"{user_new.name},{user_new.pwd}\n")

def clear_db():
    path = Path("database.txt")
    with path.open("w", encoding="utf-8") as f:
        pass