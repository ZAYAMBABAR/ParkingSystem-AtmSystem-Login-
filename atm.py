pin = 1234
balance = 50000

user_pin = int(input("Enter your PIN: "))

if user_pin == pin:
    print("Correct PIN")
    print("Your Balance is:", balance)

    withdraw = int(input("Enter amount to withdraw: "))

    if withdraw <= balance:
        balance = balance - withdraw
        print("Money Withdrawn")
        print("Remaining Balance:", balance)
    else:
        print("Not enough balance")

else:
    print("Wrong PIN")
    user_pin = int(input("Enter PIN again: "))

    if user_pin == pin:
        print("Correct PIN")
        print("Your Balance is:", balance)

    else:
        print("Wrong PIN")
        user_pin = int(input("Enter PIN last time: "))

        if user_pin == pin:
            print("Correct PIN")
            print("Your Balance is:", balance)

        else:
            print("Your card is blocked 🚫")
