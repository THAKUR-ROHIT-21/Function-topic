# 29.Sum of cubes: a³ + b³
# Input: a = 1, b = 2
# Output: ?

def cube(a,b):
    x=a**3 + b**3
    return x
num1=float(input("Enter the value of a :- "))
num2=float(input("Enter the value of b :- "))

res=cube(num1,num2)

print(f"the vale of a³ + b³ :- {res}")

