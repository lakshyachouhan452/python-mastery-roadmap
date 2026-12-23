'''Task 1 — Student management system Easy

Create a Student class with:
- Name, roll number and marks.
- A method to calculate average marks.
- A method to display student details.
- Multiple student objects.'''

class Student:
    def __init__(self,name,roll_no,marks):
        self.name=name
        self.roll_no=roll_no
        self.marks=marks
    
    def calculate(self):
        total=0
        for i in self.marks:
            total+=i
        return total/len(self.marks)

    def display(self):
        print(f"Dear {self.name}, Welcome your Roll number is : {self.roll_no}")
        print(f"Your avg marks : {self.calculate():.2f} %")
s1 = Student("Aarav", 101, [85, 90, 78, 92])
s1.display()
s2 = Student("Astitva", 110, [85, 90, 78, 92,34])
s2.display()
s3 =Student("hemant",202,[22,33,85,47,52])
s3.display()