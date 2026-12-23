'''Task 4 — Safe calculator Easy

Create a calculator that handles:
- Division by zero.
- Invalid numerical inputs.
- Invalid operators.'''

a=input("Enter the first element: ")
b=input("Enter the second element: ")
o=input("Enter operation between element :").strip()
try:
    a=float(a)
    b=float(b)
    match o:
        case '+':
            print(a+b)
        case '-':
            print(a-b)
        case '/':
            try :
                print(a/b)
            except ZeroDivisionError :
                print("Can't divide by zero.")
        case '*':
            print(a*b)
        case _:
            print("Enter a valid operation.")
except ValueError:
    print("Invalid input: please enter a valid integer.")
