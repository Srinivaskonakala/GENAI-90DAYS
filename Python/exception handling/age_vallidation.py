age=int(input("Enter your age: "))
class InvalidAgeError(Exception):
    pass
try:
    if age<18:
        raise InvalidAgeError("Age must be 18 or older.")
    print("You are eligible.")
except InvalidAgeError as e:
    print("Error:",e)