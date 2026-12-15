
import random
import string

# Get password length from user
length = int(input("Enter password length: "))

# Define characters
letters = string.ascii_letters
digits = string.digits
symbols = string.punctuation

# Combine all characters
all_characters = letters + digits + symbols

# Generate password
password = ""

for i in range(length):
    password += random.choice(all_characters)

# Display password
print("Generated Password:", password)
