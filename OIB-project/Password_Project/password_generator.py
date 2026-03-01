import random
import string

print("---Random Password Generator---")

length = int(input("Enter Password Length: "))

use_letters = input("Include letters? (yes/no); ")
use_numbers = input("Include numbers? (yes/no); ")
use_symbols = input("Include symbols? (yes/no); ")

characters = ""

if use_letters.lower() == "yes":
    characters += string.ascii_letters

if use_numbers.lower() == "yes":
    characters += string.punctuation

if characters == "":
    print("Error: you must select at least one character type.")
else:
    password = ""

    for i in range(length):
        password += random.choice(characters)

        print("\nGenerated Password:", password)

