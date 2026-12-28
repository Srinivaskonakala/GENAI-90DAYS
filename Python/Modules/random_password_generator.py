import random
import string

uppercase = string.ascii_uppercase
lowercase = string.ascii_lowercase
numbers = string.digits

password = ""

password += random.choice(uppercase)
password += random.choice(lowercase)
password += random.choice(numbers)

characters = uppercase + lowercase + numbers

for i in range(5):
    password += random.choice(characters)

password = list(password)

random.shuffle(password)

password = "".join(password)

print("Generated Password:",password)