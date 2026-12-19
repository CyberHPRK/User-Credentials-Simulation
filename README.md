# User-Credentials-Simulation
A simple way to simulate how a user or an account works, specifically for this project, the process of gaining and maintaining access, and to to experiment with credentials

# Instructions
Step 1: Getting it on your computer
+ In your terminal, paste the commands below and click enter:
        git clone <repo_link>
+ After this, you must go into the directory where you cloned it either through a CLI(Command Line Interface) or GUI(Graphical User Interface).

Step 2: Setting up a user
+ Once you are in the directory, you must first create a user in order to be able to log in.
+ In your terminal, paste the command:
        python creation.py
+ You will be asked to create a username and its password but you can already log in without having to manually set up a user first right after cloning because a user named "admin" with the password "pwd" has already been created for you by default.

Step 3: User login
+ In your terminal, paste the command:
        python main.py
+ You will be asked to enter your credentials that already exist. In case you forget your credentials, you need not to worry because I have already set up a database file called "database.txt" where a user credentials are tracked after creation and changes made to it to simulate a database where users' data is stored.
+ Note: Only one user is allowed to exist at a time because I intended for this project to only simulate one single user for a login session.

Step 4: Maintaining access
+ After gaining access via login, you will be given 5 choices to simulate the privileges that a user would typically have over their own account/profile, something which outsiders are not normally allowed to.
+ The 5 choices to simulate what a privileged user is allowed to do I have given:
1. Change username - Your username will be changed and the database file will track that change as well
2. Change password - Similarly to username change, your password itself will be changed and the database will track down that change
3. View user information - Because you have full authority over your user, you would typically be allowed to know what your own credentials are. Though in most cases, you WOULD need to enter your password in order to view it or sometimes you would not be able to view it and can only change it
4. Delete user - If a user can be created, then it can be destroyed too. On most platforms, they often ask you a confirmation question as a safety measure to not accidentally delete your account with a single click which is what my project simulates. You can create a new user anytime with creation.py
5. Exit - As you logged into your user, you would have the right to log out anytime you want when you do not need to use it anymore. Though in most places such as this, you would need to re-enter your credentials the next time you log in

# Purpose
I started this project to use it for a presentation at my university where I use it to simulate password exploitation sessions and I thought that creating my own simulation environment would be interesting and beneficial to my own learning experience. This project is intentionally made to only support one user existing at a time because I do not intend to create my own domain to host multiple users or a self-made software to hold multiple users as that would be overkill for something that was only intended to simulate password bruteforcing. I was never required to create my own user simulation but I did this mini project purely out of curiosity and my passion for tech. I did use some bits of AI in it to learn how to handle files in Python(I actually know file handling well but only in C/C++) as I know about them more than Python but I can assure you everything else here is written by my own hands because I spent hours going through trials and errors until I was able to make it work till now. As for the security risks, it it obvious something like this cannot survive in the real world because I set up my database containing credentials on a .txt file and it does not have hashing, encryption or salting but I intended for this user model to be simplified to the point even beginners are able to grasp the concepts. In any case, user databases in production-level softwares WOULD very much deploy advanced security measures to protect their credentials.

I would like to thank you for taking your time in viewing this repository, I wish you good luck in your future academics and career.

