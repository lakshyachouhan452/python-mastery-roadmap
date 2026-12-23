"""Task 2 — Banking system Medium

Create a BankAccount class that supports:
- Deposit, withdrawal and balance checking.
- Encapsulation using a private balance attribute.
- Validation for insufficient balance."""
class BankAccount:
    def __init__(self,owner,balance=0):
        self.owner=owner
        self.__balance=balance
        print(f"hello sir {self.owner}.")

    def deposit(self,amount):
        if amount<=0:
            print("Enter the valid amount.")
            return
        self.__balance+=amount
        print("Amount deposit Succesfully.")
    
    def withdrawal(self,amount):
        if self.__balance <amount or amount<0:
            print("Not sufficient balance available.")
            return
        self.__balance-=amount
        print("Amount withdrawal Succesfully.")
    
    def balance_checking(self):
        return self.__balance

a1=BankAccount('lala',5000)
print(a1.balance_checking())
a1.deposit(2000)
print(a1.balance_checking())
a1.withdrawal(6000)
print(a1.balance_checking())