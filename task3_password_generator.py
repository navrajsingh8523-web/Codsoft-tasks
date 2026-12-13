import random
import string

while True:
    length = int(input("Enter the length of your password do you want to generate:"))

    characters = string.ascii_letters + string.digits + string.punctuation

    password = ""

    for i in range(length):
        password+=random.choice(characters)

    print("Your generated password is:", password)

    choice = input("Do you want to make another password or not (yes/no) ?:")

    if choice!='yes':
        print("Thanks for using the password generator")
        break