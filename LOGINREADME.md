#  Login Authentication System (Python)

A simple **Login Authentication System** built with Python. This project demonstrates how to authenticate a user by checking a password and displaying a message based on whether the login was successful.

> **Note:** This project is intended for learning Python fundamentals and is **not** a secure authentication system for real-world applications.

## Features

* Prompts the user to enter a password.
* Verifies the entered password against a predefined password.
* Displays a message indicating whether the login was successful or failed.
* Demonstrates the use of functions and global variables.

## 🛠️ Technologies Used

* Python 3

##  Project Structure

```text
Login-Authentication-System/
│── login_system.py
│── README.md
```

##  How to Run

1. Make sure Python 3 is installed.
2. Download or clone this repository.
3. Open a terminal or command prompt.
4. Navigate to the project folder.
5. Run the program:

```bash
python login_system.py
```

##  Example

### Successful Login

```text
Please Enter a password: 1234
Login Successful
```

### Failed Login

```text
Please Enter a password: 1111
Login Failed
```

##  Concepts Practiced

* Functions
* Global Variables
* User Input
* Conditional Statements (`if` / `else`)
* Basic Authentication Logic

##  Current Limitation

The current code has a small logic issue:

* The `auth` variable should **start as `"no"`**, not `"yes"`.
* The line `auth = "yes"` should be inside the `if password == "1234":` block.
* The `welcome()` function should check for `auth == "yes"` to display a successful login.

These improvements will make the login system work as intended.

##  Future Improvements

* Allow multiple login attempts.
* Hide the password while typing using the `getpass` module.
* Store usernames and passwords in a database.
* Encrypt passwords using password hashing.
* Add user registration.
* Create a graphical user interface (GUI) using Tkinter or PyQt.
* Build a web-based login system using Flask or Django.

##  Author

Created as a beginner Python project to practice functions, variables, conditional statements, and basic user authentication.
