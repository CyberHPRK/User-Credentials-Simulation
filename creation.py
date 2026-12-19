from pathlib import Path
from user_class import create_pwd, create_username, User

# Intro
print("=============================================================")
print("                        USER CREATION                        ")
print("=============================================================", end="\n\n")

# Registration
# Create username
name_input = create_username()
# Create password
pwd_input = create_pwd()
# Completion
user = User(name_input, pwd_input)

print("\n=============================================================")
print("                   USER CREATION COMPLETE                    ")
print("=============================================================", end="\n\n")

# Database
path = Path("database.txt")
with path.open("w", encoding="utf-8") as f:
    f.write(f"{user.name},{user.pwd}\n")
