# ============================================
# CodSoft Python Internship
# Task 2 - Password Generator
# Developed by: Deepanshu Sharma
# ============================================

import random
import string


def generate_password(length, uppercase, lowercase, digits, symbols):
    characters = ""

    if uppercase:
        characters += string.ascii_uppercase

    if lowercase:
        characters += string.ascii_lowercase

    if digits:
        characters += string.digits

    if symbols:
        characters += string.punctuation

    if not characters:
        return None

    password = ''.join(random.choice(characters) for _ in range(length))
    return password


print("=" * 50)
print("        PASSWORD GENERATOR")
print("=" * 50)

while True:
    try:
        length = int(input("\nEnter password length (minimum 4): "))

        if length < 4:
            print("Password length should be at least 4.")
            continue

        break

    except ValueError:
        print("Please enter a valid number.")

print("\nChoose the characters to include.")

uppercase = input("Include Uppercase Letters? (y/n): ").lower() == 'y'
lowercase = input("Include Lowercase Letters? (y/n): ").lower() == 'y'
digits = input("Include Numbers? (y/n): ").lower() == 'y'
symbols = input("Include Symbols? (y/n): ").lower() == 'y'

password = generate_password(length, uppercase, lowercase, digits, symbols)

print("\n" + "=" * 50)

if password:
    print("Generated Password:")
    print(password)
else:
    print("Error: You must select at least one character type.")

print("=" * 50)

print("Thank you for using Password Generator!")