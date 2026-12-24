'''student ranking 

- Extract students scoring above 80.
- Sort students according to marks.
- Extract only their names.'''
students = [
    {"name": "Aman", "marks": 78},
    {"name": "Ravi", "marks": 92},
    {"name": "Lakshya", "marks": 89}
]


def score(a):
    return a['marks']>80
b=list(filter(score,students))
print(b)
 


def sor(students):
    return students['marks']
c=sorted(b,key=sor,reverse=True)
print(c)

mar=list(map(lambda x:x['name'],b))
print(mar)