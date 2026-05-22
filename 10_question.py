# 30.Simplify: (x - y)²
# Input: x = 10, y = 6
# Output: ?

def sim(x,y):
    r=(x+y)**2
    return r

num=float(input("Enter the value of X :- "))
num1=float(input("Enter the value of Y :- "))

res=sim(num,num1)
print(f"the value of (x - y)² :- {res}")