'''Task 7 — Personal diary Easy

Create a program that allows users to:
- Write diary entries.
- Read previous entries.
- Append new entries without deleting old ones.'''

class Personal:
    def __init__(self,path="dairy.txt"):
        self.path=path
    def write(self):
        a=input("Enter what to write inside diary: ")
        with open(self.path,"w") as file:
            file.write(a)
            print("Done.")
    def read(self):
        try:
            with open(self.path,'r') as file:
                print(file.read())
        except FileNotFoundError:
            print("there no such file exist.")
            return
    def append(self):
        a="\n"+input("Enter the text to append: ")
        with open(self.path,'a') as file:
            file.write(a)
            print("appended.")
a=Personal('new.txt')
# a.write()
a.read()
# a.append()
a.read()