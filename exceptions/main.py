# Exception Raise  -> ExceptionType Raise

try:
    age = int(input("Enter your age: "))

    if age <= 18:
        raise ValueError("Your age is too young")
    else:
        print("Your age is too old")

except ValueError as error_msg:
    print(error_msg)
