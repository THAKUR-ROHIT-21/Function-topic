# 31.Difference of cubes: x³ - y³
# Input: x = 4, y = 1
# Output: ?

def cubes(x,y):
    r=x**3 - y**3
    return r
num=float(input("Enter the value of X :- "))
num1=float(input("Enter the value of Y :- "))
res=cubes(num,num1)
print(f"the value of x³ - y³ :- {res} ")