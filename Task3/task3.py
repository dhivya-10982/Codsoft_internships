import random
import string

# Take user input
length = int(input("Enter the desired password length: "))

# Characters to use for password generation
letters = string.ascii_letters
digits = string.digits
symbols = string.punctuation

all_characters = letters + digits + symbols

# Generate password
password = ""
for i in range(length):
    password += random.choice(all_characters)

# Display result
print("Generated Password:", password)
