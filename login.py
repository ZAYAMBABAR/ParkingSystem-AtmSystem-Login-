auth="yes"

def login():
    password=input("Please Enter an passoword")
    if password=="1234":
        global auth
    auth="yes"


def welcome():
    if auth=="no":
        print("successful")
    else:
        print("login failed")

login()
welcome()


