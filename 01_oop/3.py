'''Task 3 — Employee management system Hard

Create a parent class Employee and child classes Developer, Manager and Intern.
- Use inheritance and method overriding.
- Implement different salary calculations using polymorphism.
- Use an abstract method called calculate_salary().'''
from abc import ABC, abstractmethod
class Employee(ABC):
    def __init__(self,name,emp_id,base_salary):
        self.name=name
        self.emp_id=emp_id
        self.base_salary=base_salary
    @abstractmethod
    def calculate_salary(self):
        pass

class Developer(Employee):
    def __init__(self,name,emp_id,base_salary,overtime_hours):
        super().__init__(name,emp_id,base_salary)
        self.overtime_hours=overtime_hours

    def calculate_salary(self):
        total = self.base_salary + (self.overtime_hours * 500)
        print(f"salary of {self.name} and id :{self.emp_id} is equal to :{total}")

class Manager(Employee):
    def __init__(self,name,emp_id,base_salary,team_bonus):
        super().__init__(name,emp_id,base_salary)
        self.team_bonus=team_bonus

    def calculate_salary(self):
        total=self.base_salary+self.team_bonus
        print(f"salary of {self.name} and id :{self.emp_id} is equal to :{total}")
        

class Intern(Employee):
    def __init__(self,name,emp_id,base_salary,stipend):
        super().__init__(name,emp_id,base_salary)
        self.stipend=stipend

    def calculate_salary(self):
        print(f"salary of {self.name} and id :{self.emp_id} is equal to :{self.stipend}")
        
s = [
    Developer("Aarav", 101, 60000, overtime_hours=10),
    Manager("Priya", 102, 80000, team_bonus=15000),
    Intern("Rohan", 103,0, stipend=15000)
]
for a in s:
    a.calculate_salary()