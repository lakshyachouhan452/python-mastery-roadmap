'''- Find the square of every number using map().
- Extract even numbers using filter().
- Sort numbers in descending order using a lambda as the sorting key and an appropriate sort direction.'''

a=[1,2,3,4,5,6,7,8,9,10]
square=list(map(lambda x:x**2,a))
print(square)

even=list(filter(lambda x: x%2==0,a))
print(even)

d=sorted(a,key=lambda x:-x,)
print(d)
print(a)