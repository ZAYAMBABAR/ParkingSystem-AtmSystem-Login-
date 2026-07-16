#  ATM System (Python)

A simple **ATM System** built with Python. This project simulates the basic functionality of an ATM, allowing users to verify their PIN, check their account balance, and withdraw money. The program also limits the number of incorrect PIN attempts to improve security.

##  Features

* Secure PIN verification.
* Allows up to **3 PIN attempts**.
* Displays the current account balance after successful login.
* Withdraw money from the account.
* Checks if there is enough balance before allowing a withdrawal.
* Blocks the card after three incorrect PIN attempts.

## 🛠️ Technologies Used

* Python 3

##  Project Structure

```text
ATM-System/
│── atm_system.py
│── README.md
```

##  How to Run

1. Make sure Python 3 is installed on your computer.
2. Download or clone this repository.
3. Open a terminal or command prompt.
4. Navigate to the project folder.
5. Run the program using:

```bash
python atm_system.py
```

##  Example

```text
Enter your PIN: 1234
Correct PIN
Your Balance is: 50000

Enter amount to withdraw: 10000

Money Withdrawn
Remaining Balance: 40000
```

### Example (Incorrect PIN)

```text
Enter your PIN: 1111
Wrong PIN
Enter PIN again: 2222
Wrong PIN
Enter PIN last time: 3333
Your card is blocked 🚫
```

##  Security Features

* Maximum of **3 PIN attempts**.
* Card is blocked after three failed login attempts.
* Prevents users from withdrawing more money than is available in the account.

##  Concepts Practiced

* Variables
* User Input (`input()`)
* Type Conversion (`int()`)
* Conditional Statements (`if`, `elif`, `else`)
* Nested `if` Statements
* Arithmetic Operations
* Basic Banking Logic

##  Future Improvements

* Store multiple users with different PINs and balances.
* Allow deposits as well as withdrawals.
* Add options to check balance, transfer money, and change the PIN.
* Store account information in a database such as SQLite or PostgreSQL.
* Record transaction history.
* Hide the PIN while typing using the `getpass` module.
* Add a graphical user interface (GUI) using Tkinter or PyQt.

##  Author

Created as a beginner Python project to practice conditional statements, user authentication, balance management, and basic banking operations.
