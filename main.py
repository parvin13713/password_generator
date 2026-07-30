import random
import string


def generate_password(length):
    characters = string.ascii_letters + string.digits + string.punctuation

    password = ""

    for i in range(length):
        password += random.choice(characters)

    return password


try:
    length = int(input("Password length: "))

    if length <= 0:
        print("Password length must be greater than 0.")

    else:
        password = generate_password(length)

        print("Generated password:")
        print(password)

        with open("passwords.txt", "a") as file:
            file.write(password + "\n")

        print("Password saved!")

except ValueError:
    print("Please enter a valid number.")