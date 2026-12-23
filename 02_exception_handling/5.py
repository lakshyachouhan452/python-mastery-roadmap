'''Task 5 — User registration Medium

Accept a username, age and password. Raise 
appropriate exceptions if any input is invalid. 
Create a custom InvalidAgeError exception.'''

class InvalidAgeError(Exception):
    pass
class User:
    def __init__(self,username,age,password):
        try :
            if not username.strip():
                raise ValueError("Username can't be empty.")
            elif age<0 or age>120:
                raise InvalidAgeError("age must be between 0 and 120.")
            elif len(password)<8:
                raise ValueError("Enter a password of minimum length of 8 .")
        except InvalidAgeError as e:
            print(f"Invalid Age :{e}")
        except ValueError as e:
            print(f"Invalid input:{e}")
        else:
            print("All good.")

        self.username=username
        self.age=age
        self.password=password
u=User('lkjh',30,"cvbh")
